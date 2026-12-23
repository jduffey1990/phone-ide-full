function publicUser(user) {
  delete user.password
  return user
}
