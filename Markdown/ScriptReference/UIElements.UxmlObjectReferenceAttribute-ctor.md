---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlObjectReferenceAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlObjectReferenceAttribute-ctor.html"
source_sha256: 4e03f47db56662df90892d2ef99e8240315d747b8f53916802db51fd5e41f9df
---

# UxmlObjectReferenceAttribute Constructor

## Declaration

```csharp
public UxmlObjectReferenceAttribute();
```

### Description

Declares that a field or property is associated with nested UXML objects.

---

## Declaration

```csharp
public UxmlObjectReferenceAttribute(string uxmlName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uxmlName | The name of the nested UXML element that the UXML Objects are serialized to. **Note**: This field can not be null or empty. |

### Description

Declares that a field or property is associated with nested UXML objects.

---

## Declaration

```csharp
public UxmlObjectReferenceAttribute(string uxmlName,
params Type[] acceptedTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uxmlName | The name of the nested UXML element that the UXML Objects are serialized to. **Note**: A null or empty value will result in the objects being serialized into the root. |
| acceptedTypes | In UI Builder, when adding a UXML Object to a field that has multiple derived types, a dropdown list appears with a selection of available types that can be added to the field. By default, this list comprises all types that inherit from the UXML object type. You can use a parameter to specify a list of accepted types to be displayed, rather than showing all available types. |

### Description

Declares that a field or property is associated with nested UXML objects.
