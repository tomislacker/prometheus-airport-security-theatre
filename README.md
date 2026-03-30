# prometheus-airport-waits

## About

Track airport security wait times.

### Disclaimer

:warning: Starting this project out being lazy and letting [Claude] do most of the work. There may
be errors and slop. This was a quick best-effort to quickly get data I wanted.

## Usage

_TODO_
With [Prometheus].

### Example

```sh
$ time uv run security_blah/airports/us/kiah.py --prometheus
INFO:__main__:Initializing Chrome WebDriver...
INFO:__main__:Loading URL: https://www.fly2houston.com/iah/security/
INFO:__main__:Page loaded, waiting for JavaScript to render...
INFO:__main__:Extracting page text...
INFO:__main__:Found 2 terminal matches
INFO:__main__:Parsed: Terminal A South = 60 min
INFO:__main__:Parsed: Terminal E = 30 min
INFO:__main__:Successfully fetched 2 terminals
INFO:__main__:Closing WebDriver...
iah_security_wait_time_minutes{terminal="Terminal A South"} 60
iah_security_wait_time_minutes{terminal="Terminal E"} 30
```

## TODO

1. Unit tests
1. Improved error handling
1. User-specified log level
1. Support more hub airports (ICAO)
   1. `KACY` (Atlantic City, NJ, USA)
   1. `KATL` (Atlanta, GA, USA)
   1. `KBNA` (Nashville, TN, USA)
   1. `KBOS` (Boston, MA, USA)
   1. `KBWI` (Baltimore, MA, USA)
   1. `KCLE` (Cleveland, OH, USA)
   1. `KCLT` (Charlotte, NC, USA)
   1. `KDAL` (Love Field, Dallas, TX, USA)
   1. `KDCA` (National, Washington DC, USA)
   1. `KDFW` (Dallas, TX, USA)
   1. `KDTW` (Detroit, MI, USA)
   1. `KEWR` (Newark, NJ, USA)
   1. `KFJK` (JFK, New York, NY, USA)
   1. `KFLL` (Fort Lauderdale, FL, USA)
   1. `KHOU` (Hobby, Houston, TX, USA)
   1. `KIAD` (Dulles, Washington DC, USA)
   1. `KLAS` (Las Vegas, NV, USA)
   1. `KLAX` (Los Angeles, CA, USA)
   1. `KLGA` (LaGuardia, New York, NY, USA)
   1. `KMCO` (Orlando, FL, USA)
   1. `KMIA` (Miami, FL, USA)
   1. `KMSP` (Minnesota St. Paul, MN, USA)
   1. `KORD` (O'Hare, Chicago, USA)
   1. `KPHL` (Philadelphia, PA, USA)
   1. `KPHX` (Phoenix, AZ, USA)
   1. `KSEA` (Seattle, WA, USA)
   1. `KSFO` (San Francisco, CA, USA)
   1. `KSLC` (Salt Lake City, UT, USA)
   1. `KTPA` (Tampa Bay, FL, USA)

## Contributing

_TODO_

[Claude]: https://claude.com/product/overview "[claude.com] Meet your thinking partner - Tackle any big, bold, bewildering challenge with Claude."
[Prometheus]: https://prometheus.io/ "[prometheus.io] Open source metrics and monitoring for your systems and services"
