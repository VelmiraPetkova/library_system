from resources.user import UserSignInResource, UserRegistryResource


routes = (
    (UserRegistryResource, "/register"),
    (UserSignInResource, '/login'),
)