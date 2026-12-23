---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.IsDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.IsDirty.html"
source_sha256: 9cc609e8435bbbea45b494ee4fc3ba129093310524f0c23f32cfd91d41800ac0
---

# [EditorUtility](EditorUtility.md).IsDirty

## Declaration

```csharp
Obsolete 


public static bool IsDirty(int instanceID);
```

## Declaration

```csharp
public static bool IsDirty(Object target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceID | The object's instance ID. |
| target | The object. |

### Returns

**bool**
True if the object has changed; otherwise false.

### Description

Gets a boolean value that indicates whether the specified object has changed since the last time it was saved.

Additional resources: [GetDirtyCount](EditorUtility.GetDirtyCount.md), [SetDirty](EditorUtility.SetDirty.md).
