---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyCollection_1-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyCollection_1-ctor.html"
source_sha256: 0517f4a40d9ca0c3178f8cc79cde4f6402d2380fd63eeeb89023961a18156039
---

# PropertyCollection<T0> Constructor

## Declaration

```csharp
public PropertyCollection<T0>(IEnumerable<IProperty<TContainer>> enumerable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| enumerable | An IEnumerable of properties to wrap. |

### Description

Initializes a new instance of the PropertyCollection\_1 struct which wraps the given enumerable.

---

## Declaration

```csharp
public PropertyCollection<T0>(List<IProperty<TContainer>> properties);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | A list of properties to wrap. |

### Description

Initializes a new instance of the PropertyCollection\_1 struct which wraps the given properties list.
