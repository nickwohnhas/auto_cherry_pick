from auto_cherry_pick import AutoCherryPick


if __name__ == '__main__':
  auto_cherry_picker = AutoCherryPick()
  auto_cherry_picker.checkout_release_branch()
  # branch off of new branch
  auto_cherry_picker.checkout_new_branch()
  
  commit_list = auto_cherry_picker.get_commit_list()
  
  for commit in commit_list:
    auto_cherry_picker.cherry_pick(commit)
  
  print("Done!")