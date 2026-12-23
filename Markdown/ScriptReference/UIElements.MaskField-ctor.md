---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MaskField-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MaskField-ctor.html"
source_sha256: c4a541635b8d00f53ce8a8f5fefe05e9d3239fb70968c25ead9e5b10ba093559
---

# MaskField Constructor

## Declaration

```csharp
public MaskField(List<string> choices,
int defaultMask,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| choices | A list of choices to populate the field. |
| defaultValue | The initial mask value for this field. |
| formatSelectedValueCallback | A callback to format the selected value. Unity calls this method automatically when a new value is selected in the field.. |
| formatListItemCallback | The initial mask value this field should use. Unity calls this method automatically when displaying choices for the field. |

### Description

Initializes and returns an instance of MaskField.

---

## Declaration

```csharp
public MaskField(string label,
List<string> choices,
int defaultMask,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The text to use as a label for the field. |
| choices | A list of choices to populate the field. |
| defaultValue | The initial mask value for this field. |
| formatSelectedValueCallback | A callback to format the selected value. Unity calls this method automatically when a new value is selected in the field.. |
| formatListItemCallback | The initial mask value this field should use. Unity calls this method automatically when displaying choices for the field. |

### Description

Initializes and returns an instance of MaskField.

---

## Declaration

```csharp
public MaskField();
```

### Description

Initializes and returns an instance of MaskField.

---

## Declaration

```csharp
public MaskField(string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The text to use as a label for the field. |

### Description

Initializes and returns an instance of MaskField.
