# QA-test-case-8
8th study of QA practices

Once again the goal of this study was to perform Test Case 6 from automationexercise.com.
I believe this was my first real experience having major problems with code.
I spent over 40 minutes trying to debug a code when I thought that the problem was with the pop-up confirmation window only to later find out the problem was that there were 2 identical texts in the page I was trying to expect 1 of them and playwright just couldn't work when there are 2 of the same.
Fixing the problem taught me to always try to specify what you are trying to locate or expect.
