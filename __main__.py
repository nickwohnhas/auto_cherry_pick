from auto_cherry_pick import AutoCherryPick
import argparse


if __name__ == '__main__':
  parser = argparse.ArgumentParser(
    prog='Auto Cherry Picker',
    description='''This program will automatically cherry pick commits from one feature branch,
                   create a new branch from a different base, and cherry pick the commits to that branch.''')

  parser.add_argument('base_branch', help='The base branch that your feature branch is based off of.  Example: main')
  parser.add_argument('feature_branch', help='The feature branch to cherry pick from.  Example: my_new_feature')
  parser.add_argument('receiving_branch', help='The secondary base branch that the new feature branch will be based off of. Example: release_candidate_123')

  args = parser.parse_args()
  auto_cherry_picker = AutoCherryPick(base_branch=args.base_branch, 
                                      feature_branch=args.feature_branch, 
                                      receiving_branch=args.receiving_branch)
    
  auto_cherry_picker.copy_commits_to_branch()
  
  
  print("Done!")