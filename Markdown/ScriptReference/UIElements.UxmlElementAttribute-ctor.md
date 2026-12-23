---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlElementAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlElementAttribute-ctor.html"
source_sha256: 3f61dbaa205b1cc2affc194599cfef4b96121fd2a6ba0e3cef83ba530a6f14b3
---

# UxmlElementAttribute Constructor

## Declaration

```csharp
public UxmlElementAttribute();
```

### Description

Exposes a type of VisualElement to UXML and UI Builder

---

## Declaration

```csharp
public UxmlElementAttribute(string uxmlName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uxmlName | Provides a custom name for the element. |

### Description

Declares a custom control with a custom element name.

---

## Declaration

```csharp
public UxmlElementAttribute(string uxmlName,
params Type[] supportedTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uxmlName | The name to use for the element in UXML, such as `my-custom-element`. |
| supportedTypes | An array of supported child element types. This can be passed as individual `Type` arguments. |

### Description

Declares a custom control with a custom element name and a list of supported child types.
