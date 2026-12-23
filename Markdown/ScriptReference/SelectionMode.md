---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SelectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SelectionMode.html"
source_sha256: 86464c859a11c66da7a7d4be0c8d79155fbb9ef55136c7840fdf2387b54db8e3
---

# SelectionMode

enumeration

## Declaration

```csharp

```

### Description

Determine the selection returned by [Selection.GetTransforms](Selection.GetTransforms.md).

The default transform selection mode is: [SelectionMode.TopLevel](SelectionMode.TopLevel.md) | [SelectionMode.ExcludePrefab](SelectionMode.ExcludePrefab.md) | [SelectionMode.Editable](SelectionMode.Editable.md), which returns all parent transforms of objects that can be edited, and aren't prefabs.

### Properties

| Property | Description |
| --- | --- |
| [Unfiltered](SelectionMode.Unfiltered.md) | Uses everything in the selection when passed to Selection.GetTransforms. |
| [TopLevel](SelectionMode.TopLevel.md) | Only return the topmost selected transform. A selected child of another selected transform will be filtered out. |
| [Deep](SelectionMode.Deep.md) | Uses the transform of the selection and all child transforms of the selection. |
| [ExcludePrefab](SelectionMode.ExcludePrefab.md) | Excludes any prefabs from the selection. |
| [Editable](SelectionMode.Editable.md) | Only include objects that can be edited. |
| [Assets](SelectionMode.Assets.md) | Uses any selected assets when passed to Selection.GetTransforms. |
| [DeepAssets](SelectionMode.DeepAssets.md) | Includes all assets and subfolders if the selection contains folders. |
