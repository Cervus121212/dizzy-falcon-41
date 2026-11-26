# The Funniest Excuse for Skipping a Meeting

[![Bounty: The Funniest Excuse for Skipping a Meeting](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.svg)](https://make.fun/bounty/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)

A small Python program that writes a single funny excuse for skipping a pointless work meeting.

The line:

> Sorry, I already watched the recording: 47 minutes of 'can everyone see my screen?'

The joke is the excuse itself: the meeting was already survived once, on playback, and the whole thing was just people asking if everyone could see their screen.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `entry.txt` into the output directory: exactly one line, at most 200 characters, with no trailing newline.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-test python3 main.py
cat /tmp/out-test/entry.txt
wc -c /tmp/out-test/entry.txt
```

The program validates the line before writing and reads the file back to confirm it matches.
