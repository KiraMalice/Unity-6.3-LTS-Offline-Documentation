---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.GetDirtyCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.GetDirtyCount.html"
source_sha256: fe22df0dbfe61615ca6283b3bb974654774123fc28a045ae91e2642baa5523d9
---

# [EditorUtility](EditorUtility.md).GetDirtyCount

## Declaration

```csharp
Obsolete 


public static int GetDirtyCount(int instanceID);
```

## Declaration

```csharp
public static int GetDirtyCount(Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | The object's instance ID. |
| target | The object. |

### Description

Returns an integer that indicates the number of times the specified object's serialized properties have changed.

This count is incremented each time a call to [SetDirty](EditorUtility.SetDirty.md) changes the object's serializable properties, and is reset to zero when the object is saved.  
  
Additional resources: [IsDirty](EditorUtility.IsDirty.md), [SetDirty](EditorUtility.SetDirty.md).
