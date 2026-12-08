def includeme(config):
    endpoints = {
        "users": ("users", ".views.users_list", ".views.users_create", ".views.users_detail", ".views.users_update", ".views.users_delete"),
        "orders": ("orders", ".views.orders_list", ".views.orders_create", ".views.orders_detail", ".views.orders_update", ".views.orders_delete"),
    }
    for resource, (name, list_view, create_view, detail_view, update_view, delete_view) in endpoints.items():
        config.add_route(f"{name}_list", f"/api/{resource}", request_method="GET")
        config.add_route(f"{name}_create", f"/api/{resource}", request_method="POST")
        config.add_route(f"{name}_detail", f"/api/{resource}/{{id:\\d+}}", request_method="GET")
        config.add_route(f"{name}_update", f"/api/{resource}/{{id:\\d+}}", request_method="PUT")
        config.add_route(f"{name}_delete", f"/api/{resource}/{{id:\\d+}}", request_method="DELETE")
        for route, view, method in (
            (f"{name}_list", list_view, "GET"),
            (f"{name}_create", create_view, "POST"),
            (f"{name}_detail", detail_view, "GET"),
            (f"{name}_update", update_view, "PUT"),
            (f"{name}_delete", delete_view, "DELETE"),
        ):
            config.add_view(view, route_name=route, request_method=method, renderer="json")
