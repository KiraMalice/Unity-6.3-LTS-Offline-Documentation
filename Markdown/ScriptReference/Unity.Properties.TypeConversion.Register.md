---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeConversion.Register.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeConversion.Register.html"
source_sha256: 69d529d11e865dea28bf6c4274bfa1cc02d441b6519052d79b1c2e7acdd53453
---

# [TypeConversion](Unity.Properties.TypeConversion.md).Register

## Declaration

```csharp
public static void Register(TypeConverter<TSource,TDestination> converter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| converter | Conversion delegate |

### Description

Registers a new converter from `TSource` to `TDestination`.
