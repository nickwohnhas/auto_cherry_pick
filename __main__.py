from auto_cherry_pick import AutoCherryPick


if __name__ == '__main__':
  auto_cherry_picker = AutoCherryPick(base_branch='master', 
                                      feature_branch='801_conservationist_email', 
                                      receiving_branch='release_candidate_260217')
  auto_cherry_picker.copy_commits_to_branch()
  
  
  print("Done!")