---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.InvalidContainerTypeException-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.InvalidContainerTypeException-ctor.html"
source_sha256: 39cc77f4a611fe321d337b26f230d561597a6726608c7ba1671df88f577839c7
---

# InvalidContainerTypeException Constructor

## Declaration

```csharp
public InvalidContainerTypeException(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The invalid container type. |

### Description

Initializes a new instance of the [MissingPropertyBagException](Unity.Properties.MissingPropertyBagException.md) class with a specified type.

---

## Declaration

```csharp
public InvalidContainerTypeException(Type type,
Exception inner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The invalid container type. |
| inner | The inner exception reference. |

### Description

Initializes a new instance of the [MissingPropertyBagException](Unity.Properties.MissingPropertyBagException.md) class with a specified type and a reference to the inner exception that is the cause of this exception.
