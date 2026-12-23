---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Presets.PresetSelector.ShowSelector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Presets.PresetSelector.ShowSelector.html"
source_sha256: 9ad09ba694238854f519a75e9e8ab405b0e90450dff1048c75e48925eef94d30
---

# [PresetSelector](Presets.PresetSelector.md).ShowSelector

## Declaration

```csharp
public static void ShowSelector(Object[] targets,
Presets.Preset currentSelection,
bool createNewAllowed);
```

## Declaration

```csharp
public static void ShowSelector(Object[] targets,
Presets.Preset currentSelection,
bool createNewAllowed,
Action<Preset> onSelectionChanged,
Action<Preset,bool> onSelectionClosed);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targets | The list of objects to which the selected Preset is applied. |
| currentSelection | The selected Preset when the window is opened. Set to 'null' for no selection. |
| createNewAllowed | Whether to show the 'Create New Preset...' button. Set to true to show the button. Set to false to hide this button. |
| onSelectionChanged | Callback invoked when the selected Preset is changed. Provides the selected preset as argument. |
| onSelectionClosed | Callback invoked when the PresetSelector window is closed. Provides as arguments the selected preset and whether or not the selction was cancelled. |

### Description

Opens a modal window to select a [Preset](Presets.Preset.md).

---

## Declaration

```csharp
public static Search.ISearchView ShowSelector(Presets.PresetType presetType,
Presets.Preset currentSelection,
SerializedProperty presetProperty,
bool createNewAllowed);
```

### Parameters

| Parameter | Description |
| --- | --- |
| presetType | Filters the list of Presets based on a specific [PresetType](Presets.PresetType.md). |
| currentSelection | The selected Preset when the window is opened. Set to 'null' for no selection. |
| presetProperty | The SerializedProperty behind an ObjectField used to select preset assets. |
| createNewAllowed | Whether to show the 'Create New Preset...' button. Set to true to show the button. Set to false to hide this button. |

### Returns

**ISearchView**
Returns the search view.

### Description

Opens a modal window to select a [Preset](Presets.Preset.md) from an object field backed by a [SerializedProperty](SerializedProperty.md).

---

## Declaration

```csharp
Obsolete 


public static void ShowSelector(Object target,
Presets.Preset currentSelection,
bool createNewAllowed,
PresetSelectorReceiver eventReceiver);
```

## Declaration

```csharp
Obsolete 


public static void ShowSelector(Presets.PresetType presetType,
Presets.Preset currentSelection,
bool createNewAllowed,
PresetSelectorReceiver eventReceiver);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | Object that identifies the type of Preset asset being selected. The modal window filters the selector view based on this object. |
| currentSelection | The selected Preset when the window is opened. Set to 'null' for no selection. |
| createNewAllowed | Whether to show the 'Create New Preset...' button. Set to true to show the button. Set to false to hide this button. |
| eventReceiver | The PresetSelectorReceiver instance that the PresetSelector uses to send events. |
| presetType | Filters the list of Presets based on a specific PresetType. Use this param to set the PresetType when no target is specified. |

### Description

OBSOLETE. Opens a modal window to select a [Preset](Presets.Preset.md).
