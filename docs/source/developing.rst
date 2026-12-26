===================
Developing museborg
===================

Release process
===============

Choose the next version number
------------------------------

It should be of the form x.y.z, and be larger than all previous versions.

Update the change log
---------------------

Edit CHANGELOG.md and add ## x.y.z at the top with a description of the new version.

Create a release PR
-------------------

It should merge develop into main, and be titled Release x.y.z. Wait for the checks to
run, then check

* that the release description is what you want (see the comment posted by the workflow)
* that the documentation rendered correctly on ReadTheDocs (click the RTD check)
* that there were no warnings in the package build (click on the "Build distribution"
  check)

If there are any issues, put more commits onto develop to fix them; the PR will update
accordingly as you go.

Merge the release PR
--------------------

Merge the PR, and check that the do_release workflow finished correctly.
Congratulations, you have a release!

