---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabUtility.GetIconForGameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabUtility.GetIconForGameObject.html"
source_sha256: c2409dc159ad6ccd0c2d439145e3722b90acbadbd216fa6ec2954f240743d073
---

# [PrefabUtility](PrefabUtility.md).GetIconForGameObject

## Declaration

```csharp
public static Texture2D GetIconForGameObject(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The GameObject to get an icon for. |

### Returns

**Texture2D**
The icon for the GameObject.

### Description

Retrieves the icon for the given GameObject.

This method returns the icon for the GameObject, as it appears in the Hierarchy or Project Browser. Prefab instance or Asset roots have a Prefab, Prefab Mode, or Prefab Variant icon, while other GameObjects have a regular GameObject icon.
