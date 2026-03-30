#!/usr/bin/env python3
"""
Fetcher for IAH (Houston) security checkpoint wait times.
Returns JSON data suitable for Prometheus metrics.
"""

import json
import logging
import re
import traceback
from typing import Dict, Any, List

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options
except ImportError:
    logging.warning("Selenium not installed. Install with: pip install selenium")
    webdriver = None


logger = logging.getLogger(__name__)


def fetch_iah_security_waits() -> Dict[str, Any]:
    """
    Fetch IAH security checkpoint wait times from fly2houston.com.

    Returns:
        Dictionary with security wait time data in Prometheus-compatible format.
        Example: {
            "airport": "IAH",
            "terminals": [
                {"name": "Terminal A South", "wait_time_minutes": 60},
                {"name": "Terminal E", "wait_time_minutes": 30}
            ]
        }
    """
    if webdriver is None:
        raise ImportError("Selenium is required. Install with: pip install selenium")

    url = "https://www.fly2houston.com/iah/security/"

    # Set up Chrome options for headless mode
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")

    driver = None
    try:
        logger.info("Initializing Chrome WebDriver...")
        driver = webdriver.Chrome(options=chrome_options)
        logger.info(f"Loading URL: {url}")
        driver.get(url)
        logger.info("Page loaded, waiting for JavaScript to render...")

        import time
        time.sleep(3)  # Give JavaScript time to render content

        terminals = _parse_wait_times(driver)

        logger.info(f"Successfully fetched {len(terminals)} terminals")
        return {
            "airport": "IAH",
            "terminals": terminals,
            "source": url
        }

    except Exception as e:
        logger.error(f"Error fetching IAH security wait times: {e}")
        logger.error(traceback.format_exc())
        return {
            "airport": "IAH",
            "terminals": [],
            "error": str(e),
            "source": url
        }
    finally:
        if driver:
            logger.info("Closing WebDriver...")
            driver.quit()


def _parse_wait_times(driver) -> List[Dict[str, Any]]:
    """
    Parse security wait times from the rendered page content.
    """
    terminals = []

    try:
        logger.info("Extracting page text...")
        body = driver.find_element("tag name", "body")
        page_text = body.text
        logger.debug(f"Page text length: {len(page_text)} characters")

        # Look for patterns: Terminal X [newline] Hours: ... [newline] NNN min
        # Format: "Terminal A South\nHours: 3:00 a.m. - 11:00 p.m.\n60 min"
        matches = re.findall(
            r"(Terminal [A-E][^\n]*)\n[^\n]*\n(\d+)\s*min",
            page_text,
            re.IGNORECASE | re.DOTALL
        )
        logger.info(f"Found {len(matches)} terminal matches")

        for terminal_name, wait_time in matches:
            # Clean up the name - remove IAH prefix if present
            clean_name = terminal_name.replace("IAH ", "").strip()
            logger.info(f"Parsed: {clean_name} = {wait_time} min")
            terminals.append({
                "name": clean_name,
                "wait_time_minutes": int(wait_time)
            })

    except Exception as e:
        logger.error(f"Error parsing wait times: {e}")
        logger.error(traceback.format_exc())

    return terminals


def to_prometheus_format(data: Dict[str, Any]) -> str:
    """
    Convert wait time data to Prometheus text format.

    Returns:
        Prometheus-format string with metrics.
    """
    lines = []

    if "error" in data:
        lines.append(f"# ERROR: {data['error']}")
        lines.append("iah_security_wait_time_minutes 0")
        return "\n".join(lines)

    for terminal in data.get("terminals", []):
        metric_name = f'iah_security_wait_time_minutes{{terminal="{terminal["name"]}"}}'
        lines.append(f"{metric_name} {terminal['wait_time_minutes']}")

    return "\n".join(lines)


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO)

    data = fetch_iah_security_waits()

    # Output as JSON by default
    if len(sys.argv) > 1 and sys.argv[1] == "--prometheus":
        print(to_prometheus_format(data))
    else:
        print(json.dumps(data, indent=2))
