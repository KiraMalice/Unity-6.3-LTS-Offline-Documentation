---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.EntityIdsToGUIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.EntityIdsToGUIDs.html"
source_sha256: 91a3b302562f72d13cc79b8bf03c5ebfc4c577af1c0bbffb227294f558adf0ee
---

# [AssetDatabase](AssetDatabase.md).EntityIdsToGUIDs

## Declaration

```csharp
public static void EntityIdsToGUIDs(NativeArray<EntityId> entityIds,
NativeArray<GUID> guidsOut);
```

### Description

Sets a NativeArray of UnityEditor.GUIDs for every valid EntityId that is an asset.

Both arrays must be the same length and initialised before calling. The caller is responsible for the lifetime of these arrays. If an EntityId is not valid or does not refer to an Object that is an asset, the GUID will be set to default.
