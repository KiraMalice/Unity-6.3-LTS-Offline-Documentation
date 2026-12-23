---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeUtility.TryInstantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeUtility.TryInstantiate.html"
source_sha256: efec0528bcf56112a460ccea7a64f371f6f17db66262b25210bf756ccaf4a855
---

# [TypeUtility](Unity.Properties.TypeUtility.md).TryInstantiate

## Declaration

```csharp
public static bool TryInstantiate(out T instance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instance | When this method returns, contains the created instance, if type instantiation succeeded; otherwise, the default value for `T`. |

### Returns

**bool**
`true` if a new instance of type `T` was created; otherwise, `false`.

### Description

Creates a new instance of the specified `T`.

---

## Declaration

```csharp
public static bool TryInstantiate(Type derivedType,
out T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| derivedType | The type we want to create a new instance of. |
| value | When this method returns, contains the created instance, if type instantiation succeeded; otherwise, the default value for `T`. |

### Returns

**bool**
`true` if a new instance of the given type could be created.

### Description

Tries to create a new instance of the given type type and returns it as `T`.
