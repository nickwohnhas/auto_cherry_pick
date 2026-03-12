import subprocess

class AutoCherryPick:
  
  def get_commit_list(self):
    output = subprocess.check_output(['git', 'log', '--pretty=format:"%H"', 'master..native_arm_support_ams'])
    decoded_output = output.decode("utf-8")
    
    split_list = decoded_output.split()
    
    split_list.reverse()
  
    return split_list

  def checkout_release_branch(self):
    subprocess.check_output(['git', 'checkout', 'release_candidate_260217'])
  
  def checkout_new_branch(self):
    subprocess.check_output(['git', 'checkout', '-B', 'cherry_pick_260217'])
  
  def cherry_pick(self, commit):    
    subprocess.check_output(['git', 'cherry-pick', commit])

