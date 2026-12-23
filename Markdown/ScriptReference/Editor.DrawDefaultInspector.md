---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.DrawDefaultInspector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.DrawDefaultInspector.html"
source_sha256: 50d8cd7d727dd87284b4021c25a1e99c9c36b0a9a34f20ff88e00c5c567f2654
---

# [Editor](Editor.md).DrawDefaultInspector

## Declaration

```csharp
public bool DrawDefaultInspector();
```

### Returns

**bool**
Returns true if any GUI controls in the default Inspector changed the value of the input data, otherwise returns false.

### Description

Draws the built-in Inspector.

Call this method, within the OnInspectorGUI method, to automatically draw the Inspector.
This is useful if you want to add a few buttons without having to redo the entire Inspector.
Additional resources: [OnInspectorGUI](Editor.OnInspectorGUI.md).

```csharp
// This example shows a custom inspector for an
// object "MyPlayer", which has a variable speed.
using UnityEngine;
using UnityEditor;

class MyPlayer : MonoBehaviour
{
    // Hide this field so that it is not shown twice when drawing the default Inspector.
    [HideInInspector]
    public float speed;

    public int gear;
}

[CustomEditor(typeof(MyPlayer))]
public class Example : Editor
{
    public override void OnInspectorGUI()
    {
        MyPlayer targetPlayer = (MyPlayer)target;
        EditorGUILayout.LabelField ("Some help", "Some other text");

        targetPlayer.speed = EditorGUILayout.Slider ("Speed", targetPlayer.speed, 0, 100);

        // Show default inspector property editor
        if(DrawDefaultInspector())
            Debug.Log("Gear was changed!");
    }
}
```
