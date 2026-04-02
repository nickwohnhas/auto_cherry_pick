# Auto-Cherry-Pick 
This is a command line tool to automate a common workflow.  It is essentially a python wrapper that executes git commands to cherry pick commits from one branch to another.
<br>
Auto-Cherry-Pick will take the commits on a given feature branch, create a new branch, apply those commits to the new branch, and then push the branch.  The use case for this occurs when work exists on a feature branch pointed at one base branch, and needs to also exist on a separate base branch, such as a "release candidate".

# Installation
This cli uses native Python3 modules.  Just makes sure you have installed python >= '3.8'

# Usage
`python3 ../auto_cherry_pick master i928_program_event_sort release_candidate_260316`

This will result in a new branch created called "cherry_pick_i928_program_event_sort_to_release_candidate_260217" with all of the commits existing between master..i928_program_event_sort.
