from resources.ai import AIChatResource
from resources.user import UserSignInResource, UserRegistryResource


routes = (
    (UserRegistryResource, "/register"),
    (UserSignInResource, '/login'),
    (AIChatResource, "/ai/chat"),

)