---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.AddComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.AddComponent.html"
source_sha256: c3c7005d39d53cf4a40dfbc598b65486f39d297119bfbd464e45cee243b0ef0e
---

# [Undo](Undo.md).AddComponent

## Declaration

```csharp
public static Component AddComponent(GameObject gameObject,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The game object you want to add the component to. |
| type | The type of component you want to add. |

### Returns

**Component**
The newly added component.

### Description

Adds a component to the game object and registers an undo operation for this action.

If the undo is performed, the newly added component will be destroyed.

---

## Declaration

```csharp
public static T AddComponent(GameObject gameObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | The game object you want to add the component to. |

### Returns

**T**
The newly added component.

### Description

Generic version.
