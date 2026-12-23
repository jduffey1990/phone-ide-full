`None == None` is `True`.
In Django, `AnonymousUser.pk` and `.id` are `None`, and a post whose author was removed with `on_delete=models.SET_NULL` has `owner_id` `None`.
Compare the two and every anonymous visitor owns every orphaned post.

The comparison is only meaningful once both sides are real identities.
That is why DRF permission classes usually start with `request.user.is_authenticated`, and why `IsAuthenticated` sits before an ownership permission in `permission_classes`.

Rule of thumb: authenticate, then authorize. Never let "no user" reach an equality check.
