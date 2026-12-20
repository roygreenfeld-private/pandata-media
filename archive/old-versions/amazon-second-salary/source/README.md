# Amazon interview practice — second-highest salary

The [Data Engineering internship candidate report](https://leetcode.com/discuss/post/2744363/Amazon-data-engineering-internship-interview/) mentions the second-highest salary in IT and lists employee, department and salary tables. A [BI Engineer internship candidate](https://www.interviewquery.com/guides/amazon-business-intelligence/experiences/4104) also reports a second-highest-salary question at Amazon, without specifying a department. These are candidate accounts. Amazon has not supplied this material.

The example uses a simplified view, `pay`, with each employee's current department and salary in one row. The fictional amounts, tie, clarification, SQL solution and edge case are our own. We count each distinct non-null IT salary once. Fewer than two distinct salaries yield no rows.

Run `python source/build.py` from this folder with Python 3.10+, Playwright with Chromium (or set `CHROMIUM_PATH` to the browser executable), ffmpeg and Noto Color Emoji installed. The build tests the displayed SQL in SQLite, extracts the complete video frames and sheet tiles from the repo, and renders the six PNGs. The original photo backgrounds are retained. All paths are repo-relative.
