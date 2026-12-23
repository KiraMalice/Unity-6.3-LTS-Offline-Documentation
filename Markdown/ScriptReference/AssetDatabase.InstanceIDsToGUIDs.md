---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.InstanceIDsToGUIDs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.InstanceIDsToGUIDs.html"
source_sha256: 96f65efeca899a821afd898a6103d453cd4d17c1cf5dbc28689b94c52dcb3c88
---

**Method group is Obsolete**

# [AssetDatabase](AssetDatabase.md).InstanceIDsToGUIDs

## Declaration

```csharp
Obsolete 


public static void InstanceIDsToGUIDs(NativeArray<int> instanceIDs,
NativeArray<GUID> guidsOut);
```

### Description

Sets a NativeArray of UnityEditor.GUIDs for every valid Instance ID that is an asset.

Both arrays must be the same length and initialised before calling. The caller is responsible for the lifetime of these arrays. If an Instance ID is not valid or does not refer to an Object that is an asset, the GUID will be set to default.
