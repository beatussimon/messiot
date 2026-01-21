from rest_framework import permissions

class HasRolePermission(permissions.BasePermission):
    """
    Allows access only if user has a role with the specified permission.
    """
    permission_codename = None  # override in view

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.user.is_staff:
            return True  # staff bypasses everything
        user_perms = set()
        for user_role in request.user.user_roles.all():
            perms = user_role.role.permissions.all()
            user_perms.update([p.codename for p in perms])
        return self.permission_codename in user_perms
