---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.html"
source_sha256: de77391eefff5fe5579e9efb660d276d5d58b79ffd1bb25f401e2a4293d03264
---

# ObjectPreview

class in
UnityEditor

## Declaration

```csharp

```

### Description

Base Class to derive from when creating Custom Previews.

You specify which type is the preview for by using the CustomPreview attribute derived from [ObjectPreview](ObjectPreview.md).
Below you can see an small example that will display the name of the object being inspected. The preview window will appear at the bottom of the Inspector window.

```csharp
using UnityEngine;
using UnityEditor;

[CustomPreview(typeof(GameObject))]
public class MyPreview : ObjectPreview
{
    public override bool HasPreviewGUI()
    {
        return true;
    }

    public override void OnPreviewGUI(Rect r, GUIStyle background)
    {
        GUI.Label(r, target.name + " is being previewed");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [target](ObjectPreview-target.md) | The object currently being previewed. |

### Public Methods

| Method | Description |
| --- | --- |
| [Cleanup](ObjectPreview.Cleanup.md) | Use this function to release resources allocated by the ObjectPreview implementation. |
| [CreatePreview](ObjectPreview.CreatePreview.md) | See Editor.CreatePreview. |
| [DrawPreview](ObjectPreview.DrawPreview.md) | This is the first entry point for Preview Drawing. |
| [GetInfoString](ObjectPreview.GetInfoString.md) | Implement this method to show object information on top of the object preview. |
| [GetPreviewTitle](ObjectPreview.GetPreviewTitle.md) | Override this method if you want to change the label of the Preview area. |
| [HasPreviewGUI](ObjectPreview.HasPreviewGUI.md) | Can this component be Previewed in its current state? |
| [Initialize](ObjectPreview.Initialize.md) | Called when the Preview gets created with the objects being previewed. |
| [MoveNextTarget](ObjectPreview.MoveNextTarget.md) | Called to iterate through the targets, this will be used when previewing more than one target. |
| [OnInteractivePreviewGUI](ObjectPreview.OnInteractivePreviewGUI.md) | Implement to create your own interactive custom preview. Interactive custom previews are used in the preview area of the inspector and the object selector. |
| [OnPreviewGUI](ObjectPreview.OnPreviewGUI.md) | Implement to create your own custom preview for the preview area of the inspector, primary editor headers and the object selector. |
| [OnPreviewSettings](ObjectPreview.OnPreviewSettings.md) | Override this method if you want to show custom controls in the preview header. |
| [ResetTarget](ObjectPreview.ResetTarget.md) | Called to Reset the target before iterating through them. |
