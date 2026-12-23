---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.SetParent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.SetParent.html"
source_sha256: b6dae2bfe44bbd6b44fd45cf3e3a87da6f628add02a08864ab4bebe57163c117
---

# [TransformHandle](TransformHandle.md).SetParent

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public void SetParent(TransformHandle p);
```

## Declaration

```csharp
public void SetParent(TransformHandle parent,
bool worldPositionStays);
```

### Parameters

| Parameter | Description |
| --- | --- |
| parent | The parent TransformHandle to use. |
| worldPositionStays | If true, the parent-relative position, scale and rotation are modified such that the object keeps the same world space position, rotation and scale as before. |

### Description

Set the parent of the transform.

This method is the same as the [parent](TransformHandle-parent.md) property except that it also lets the [TransformHandle](TransformHandle.md) keep its local orientation rather than its global orientation.
This means for example, if the GameObject was previously next to its parent, setting `worldPositionStays` to false will move the GameObject to be positioned next to its new parent in the same way.  
  
The default value of `worldPositionStays` argument is true.  
  
The following images are of a scene with three GameObjects: a new parent cube, a parent sphere, and a child sphere.  
  
![](../../StaticFiles/ScriptRefImages/TransformSetParentOriginal.png)  
  
The new parent cube is on the left of the screen and the child sphere is in its original position, next to the parent sphere on the right of the screen.  
  
![](../../StaticFiles/ScriptRefImages/TransformSetParentWorldTrue.png)  
  
After calling `SetParent` with `worldPositionStays` set to true, all objects are in the same position as their original positions.  
  
![](../../StaticFiles/ScriptRefImages/TransformSetParentWorldFalse.png)  
  
After calling `SetParent` with `worldPositionStays` set to false, the child sphere is in the same position but is now relative to the new parent cube instead.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    public GameObject child;

    public TransformHandle parent;

    //Invoked when a button is clicked.
    public void Example(TransformHandle newParent)
    {
        // Sets "newParent" as the new parent of the child GameObject.
        child.transformHandle.SetParent(newParent);

        // Same as above, except worldPositionStays set to false
        // makes the child keep its local orientation rather than
        // its global orientation.
        child.transformHandle.SetParent(newParent, false);

        // Setting the parent to ‘TransformHandle.None’ unparents the GameObject
        // and turns child into a top-level object in the hierarchy
        child.transformHandle.SetParent(TransformHandle.None);
    }
}
```
