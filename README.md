# Duplicate Sentence Finder

Identify repeated sentences across case and whitespace differences. Return the normalized sentence and its one-based positions.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
"One! Two. ONE?"
~~~

## Expected output

~~~json
{
  "one": [
    1,
    3
  ]
}
~~~

## Second case

For this input

~~~json
"A. B."
~~~

the result is

~~~json
{}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
