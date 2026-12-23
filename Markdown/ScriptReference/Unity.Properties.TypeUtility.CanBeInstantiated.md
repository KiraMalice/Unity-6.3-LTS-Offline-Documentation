---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeUtility.CanBeInstantiated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeUtility.CanBeInstantiated.html"
source_sha256: 20b8cd67882a227bf7d7acc7e4fe4d72ca78bca63cd5e1fd8b6aa5ce0673fd4c
---

# [TypeUtility](Unity.Properties.TypeUtility.md).CanBeInstantiated

## Declaration

```csharp
public static bool CanBeInstantiated(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type to query. |

### Returns

**bool**
`true` if the given type is instantiatable.

### Description

Returns `true` if the specified type is instantiatable.

Instantiatable is defined as either having a default or implicit constructor or having a registered instantiation method.

---

## Declaration

```csharp
public static bool CanBeInstantiated();
```

### Returns

**bool**
`true` if type `T` is instantiatable.

### Description

Returns `true` if type `T` is instantiatable.

Instantiatable is defined as either having a default or implicit constructor or having a registered instantiation method.
