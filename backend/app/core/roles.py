USER = "user"
CUSTOMER = "customer"
OWNER = "owner"
ADMIN = "admin"
# Unified user model: any user/customer/owner can list and rent
MARKETPLACE_USER = {USER, CUSTOMER, OWNER}
ALL_ROLES = {USER, CUSTOMER, OWNER, ADMIN}
