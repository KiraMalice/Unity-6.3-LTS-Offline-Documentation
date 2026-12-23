---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.IsAddedComponentOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.IsAddedComponentOverride.html"
source_sha256: ae54fd66fe60dc946aef59c87559df5de29733dfa42f2b25d1ab1444f0ffc84e
---

# [PrefabUtility](PrefabUtility.md).IsAddedComponentOverride

## Declaration

```csharp
public static bool IsAddedComponentOverride(Object component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The component to check. |

### Returns

**bool**
True if the component is an added component.

### Description

Returns true if the given component is added to a Prefab instance as an override.

Returns true if the component exists on the Prefab instance and not on the Prefab Asset. Returns false if the component exists on the Prefab Asset too, or if it’s a component on a regular GameObject which is not part of a Prefab instance.
