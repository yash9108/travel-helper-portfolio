# Travel Helper

This Python 3 command-line utility lists directed routes, filters by origin or shows routes at or below a distance limit. It filters individual records and does not calculate shortest paths.

## Source and edits

The supplied travelhelper.py appears to be coursework. Its author and subject have not been independently verified. The only script edit replaces the three print statements in myinfo() (original lines 58–60) with a neutral portfolio label. This removes the name, student number and completion date from the -v message. File handling, argument checks and route logic are unchanged. The source contained no apparent credentials, private paths or embedded locations.

This README and fictional-routes.csv are new. No original route dataset was available for review. All three example routes, labels and distances are invented.

## Input and dependencies

Only Python 3 and its standard library modules os and sys are required. Supply a readable local text file as the final argument. Use one directed route per line with no header, in the form `origin,destination,integer_kilometres`. Blank lines are ignored. The parser splits on literal commas, so avoid embedded commas, quoting and spaces around delimiters. Origin matching is case-sensitive. Malformed rows can cause errors.

## Usage examples

From this folder, the following commands illustrate the interface inferred from the source.

```sh
python3 travelhelper.py -a fictional-routes.csv
python3 travelhelper.py -o Fictional_A fictional-routes.csv
python3 travelhelper.py -d 20 fictional-routes.csv
python3 travelhelper.py -v fictional-routes.csv
```

The original argument check requires a trailing argument even for -v, which ignores the file. The script was reviewed and parsed for syntax only. It was not run, and no runtime results are claimed.
