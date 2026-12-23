---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.MissingPropertyBagException-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.MissingPropertyBagException-ctor.html"
source_sha256: c54f6a1d7c45271ca87bfa26ce354ff354d18be0353b0a72b33a5b1cdb8d918d
---

# MissingPropertyBagException Constructor

## Declaration

```csharp
public MissingPropertyBagException(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type for which no property bag was found. |

### Description

Initializes a new instance of the [MissingPropertyBagException](Unity.Properties.MissingPropertyBagException.md) class with a specified type.

---

## Declaration

```csharp
public MissingPropertyBagException(Type type,
Exception inner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type for which no property bag was found. |
| inner | The inner exception reference. |

### Description

Initializes a new instance of the [MissingPropertyBagException](Unity.Properties.MissingPropertyBagException.md) class with a specified type and a reference to the inner exception that is the cause of this exception.
