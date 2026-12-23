---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownField-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownField-ctor.html"
source_sha256: 1f51862e59c3270ed6badf65b40b38fcd32d0734c5cb54c78a6c7725f2406810
---

# DropdownField Constructor

## Declaration

```csharp
public DropdownField();
```

### Description

Construct an empty DropdownField.

---

## Declaration

```csharp
public DropdownField(string label);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label to display in front of the field. |

### Description

Construct a DropdownField with a Label in front.

---

## Declaration

```csharp
public DropdownField(List<string> choices,
string defaultValue,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| choices | The list of choices to display in the dropdown. |
| defaultValue | The default value selected from the dropdown. |
| formatSelectedValueCallback | Callback to format the selected value. |
| formatListItemCallback | Callback to format the list items displayed in the dropdown. |

### Description

Construct a DropdownField.

---

## Declaration

```csharp
public DropdownField(string label,
List<string> choices,
string defaultValue,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label to display in front of the field. |
| choices | The list of choices to display in the dropdown. |
| defaultValue | The default value selected from the dropdown. |
| formatSelectedValueCallback | Callback to format the selected value. |
| formatListItemCallback | Callback to format the list items displayed in the dropdown. |

### Description

Construct a DropdownField.

---

## Declaration

```csharp
public DropdownField(List<string> choices,
int defaultIndex,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| choices | The list of choices to display in the dropdown. |
| defaultIndex | The index of the choice selected by default. |
| formatSelectedValueCallback | Callback to format the selected value. |
| formatListItemCallback | Callback to format the list items displayed in the dropdown. |

### Description

Construct a DropdownField.

---

## Declaration

```csharp
public DropdownField(string label,
List<string> choices,
int defaultIndex,
Func<string,string> formatSelectedValueCallback,
Func<string,string> formatListItemCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | The label to display in front of the field. |
| choices | The list of choices to display in the dropdown. |
| defaultIndex | The index of the choice selected by default. |
| formatSelectedValueCallback | Callback to format the selected value. |
| formatListItemCallback | Callback to format the list items displayed in the dropdown. |

### Description

Construct a DropdownField.
