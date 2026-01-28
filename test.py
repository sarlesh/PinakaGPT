from foundry_local import FoundryLocalManager

manager = FoundryLocalManager()    # this boots the service
manager.start_service()            # explicitly start
catalog = manager.list_catalog_models()
print(catalog)