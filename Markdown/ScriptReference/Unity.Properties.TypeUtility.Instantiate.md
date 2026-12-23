---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeUtility.Instantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeUtility.Instantiate.html"
source_sha256: 30d4160b3219d789b9f165193ea6cb9a11cab22389f795cbfd3cb0b158af626d
---

# [TypeUtility](Unity.Properties.TypeUtility.md).Instantiate

## Declaration

```csharp
public static T Instantiate();
```

### Returns

**T**
A new instance of the `T`.

### Description

Creates a new instance of the specified `T`.

---

## Declaration

```csharp
public static T Instantiate(Type derivedType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| derivedType | The type we want to create a new instance of. |

### Returns

**T**
a new instance of the `T` type.

### Description

Creates a new instance of the given type type and returns it as `T`.
