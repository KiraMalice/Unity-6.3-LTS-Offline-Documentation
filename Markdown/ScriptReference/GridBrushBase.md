---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridBrushBase.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridBrushBase.html"
source_sha256: 8ef2c47ae25eef80d3f7c0cb2ba6c4d8d2a2a8cbe3d30bd0c08c094294f52161
---

# GridBrushBase

class in
UnityEngine

/

Inherits from:[ScriptableObject](ScriptableObject.md)

/

Implemented in:[UnityEngine.TilemapModule](UnityEngine.TilemapModule.md)

## Declaration

```csharp

```

### Description

Base class for authoring data on a grid with grid painting tools like paint, erase, pick, select and fill.

Inheriting this class and/or creating brush asset instances from your inherited class, you can create custom brushes which react to high level grid events like paint, erase, pick, select and fill.

```csharp
using UnityEngine;

// Paints two Prefabs in checkerboard pattern
[CreateAssetMenu]
public class CheckerboardBrush : GridBrushBase
{
    public GameObject prefabA;
    public GameObject prefabB;

    public override void Paint(GridLayout grid, GameObject brushTarget, Vector3Int position)
    {
        bool evenCell = Mathf.Abs(position.y + position.x) % 2 > 0;
        GameObject toBeInstantiated = evenCell ? prefabA : prefabB;

        if (toBeInstantiated != null)
        {
            GameObject newInstance = Instantiate(toBeInstantiated, grid.CellToWorld(position), Quaternion.identity);
            newInstance.transform.SetParent(brushTarget.transform);
        }
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [BoxErase](GridBrushBase.BoxErase.md) | Erases data on a grid within the given bounds. |
| [BoxFill](GridBrushBase.BoxFill.md) | Box fills tiles and GameObjects into given bounds within the selected layers. |
| [ChangeZPosition](GridBrushBase.ChangeZPosition.md) | Changes the Z position of the GridBrushBase. |
| [Erase](GridBrushBase.Erase.md) | Erases data on a grid within the given bounds. |
| [Flip](GridBrushBase.Flip.md) | Flips the grid brush in the given FlipAxis. |
| [FloodFill](GridBrushBase.FloodFill.md) | Flood fills data onto a grid given the starting coordinates of the cell. |
| [Move](GridBrushBase.Move.md) | Move is called when user moves the area previously selected with the selection marquee. |
| [MoveEnd](GridBrushBase.MoveEnd.md) | MoveEnd is called when user has ended the move of the area previously selected with the selection marquee. |
| [MoveStart](GridBrushBase.MoveStart.md) | MoveEnd is called when user starts moving the area previously selected with the selection marquee. |
| [Paint](GridBrushBase.Paint.md) | Paints data into a grid within the given bounds. |
| [Pick](GridBrushBase.Pick.md) | Picks data from a grid given the coordinates of the cells. |
| [ResetZPosition](GridBrushBase.ResetZPosition.md) | Resets Z position changes of the GridBrushBase. |
| [Rotate](GridBrushBase.Rotate.md) | Rotates all tiles on the grid brush with the given RotationDirection. |
| [Select](GridBrushBase.Select.md) | Select an area of a grid. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |
| [CreateInstance](ScriptableObject.CreateInstance.md) | Creates an instance of a scriptable object. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [Awake](ScriptableObject.Awake.md) | Called when an instance of ScriptableObject is created. |
| [OnDestroy](ScriptableObject.OnDestroy.md) | This function is called when the scriptable object will be destroyed. |
| [OnDisable](ScriptableObject.OnDisable.md) | This function is called when the scriptable object goes out of scope. |
| [OnEnable](ScriptableObject.OnEnable.md) | This function is called when the object is loaded. |
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
