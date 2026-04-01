import subprocess

class AutoCherryPick:

  def __init__(self, base_branch, feature_branch, receiving_branch):
    self.base_branch = base_branch
    self.feature_branch = feature_branch
    self.receiving_branch = receiving_branch
    
  def get_commit_list(self):
    output = subprocess.check_output(['git', 'log', '--pretty=format:"%H"', f"{self.base_branch}..{self.feature_branch}"])
    decoded_output = output.decode("utf-8")
    stripped_output = decoded_output.replace('"', '').replace("'", '')
    split_list = stripped_output.split()
    
    split_list.reverse()
  
    return split_list
  
  def copy_commits_to_branch(self):
    # checkout feature branch first
    self.checkout_existing_branch(self.feature_branch)
    self.pull_branch(self.feature_branch)
    
    commit_list = self.get_commit_list()
    
    # now we need to checkout the secondary branch (usually a release candidate)
    self.checkout_existing_branch(self.receiving_branch)
    self.pull_branch(self.receiving_branch)
    
    # branch off the release candidate
    self.checkout_new_branch(f"cherry_pick_{self.feature_branch}_to_{self.receiving_branch}")
  
    for commit in commit_list:
      self.cherry_pick(commit)

    self.set_upstream_branch(f"cherry_pick_{self.feature_branch}_to_{self.receiving_branch}")

  def checkout_existing_branch(self, branch):
    subprocess.call(['git', 'checkout', branch])
  
  def checkout_new_branch(self, branch):
    subprocess.call(['git', 'checkout', '-B', branch])
  
  def cherry_pick(self, commit):    
    subprocess.call(['git', 'cherry-pick', commit])
  
  def set_upstream_branch(self, branch):
    subprocess.call(['git', 'push', '--set-upstream', 'origin', branch])
  
  def pull_branch(self, branch):
    subprocess.call(['git', 'pull', 'origin', branch])

