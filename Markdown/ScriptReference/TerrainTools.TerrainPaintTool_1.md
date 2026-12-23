---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintTool_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintTool_1.html"
source_sha256: 646eb20b98a1d411d1120513e8c4ca77048ad096800add6d798a1b1deeaf9a5a
---

# TerrainPaintTool<T0>

class in
UnityEditor.TerrainTools

/

Inherits from:[ScriptableSingleton\_1](ScriptableSingleton_1.md)

## Declaration

```csharp

```

### Description

Base class for terrain painting tools.

Derive from this class to implement your own terrain painting tools.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.TerrainTools;

namespace UnityEditor.TerrainTools
{
    public class MyPaintHeightTool : TerrainPaintTool<MyPaintHeightTool>
    {
        Material m_Material = null;
        Material GetPaintMaterial()
        {
            if (m_Material == null)
                m_Material = new Material(Shader.Find("Hidden/Terrain/PaintHeight"));
            return m_Material;
        }

        public override string GetName()
        {
            return "My Paint Height Tool";
        }

        public override string GetDescription()
        {
            return "Left click to raise.\n\nHold shift and left click to lower.";
        }

        public override void OnRenderBrushPreview(Terrain terrain, IOnSceneGUI editContext)
        {
            TerrainPaintUtilityEditor.ShowDefaultPreviewBrush(terrain, editContext.brushTexture, editContext.brushSize);
        }

        public override bool OnPaint(Terrain terrain, IOnPaint editContext)
        {
            Material mat = TerrainPaintUtility.GetBuiltinPaintMaterial();

            float rotationDegrees = 0.0f;
            BrushTransform brushXform = TerrainPaintUtility.CalculateBrushTransform(terrain, editContext.uv, editContext.brushSize, rotationDegrees);
            PaintContext paintContext = TerrainPaintUtility.BeginPaintHeightmap(terrain, brushXform.GetBrushXYBounds());

            // apply brush
            Vector4 brushParams = new Vector4(editContext.brushStrength * 0.01f, 0.0f, 0.0f, 0.0f);
            mat.SetTexture("_BrushTex", editContext.brushTexture);
            mat.SetVector("_BrushParams", brushParams);
            TerrainPaintUtility.SetupTerrainToolMaterialProperties(paintContext, brushXform, mat);

            Graphics.Blit(paintContext.sourceRenderTexture, paintContext.destinationRenderTexture, mat, (int)TerrainBuiltinPaintMaterialPasses.RaiseLowerHeight);

            TerrainPaintUtility.EndPaintHeightmap(paintContext, "Terrain Paint - MyPaintHeightTool");
            return false;
        }
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [GetDescription](TerrainTools.TerrainPaintTool_1.GetDescription.md) | Retrieves the description of the custom terrain tool. |
| [GetName](TerrainTools.TerrainPaintTool_1.GetName.md) | Retrieves the name of the custom terrain tool. |
| [OnDisable](TerrainTools.TerrainPaintTool_1.OnDisable.md) | Called when the tool is destroyed. |
| [OnEnable](TerrainTools.TerrainPaintTool_1.OnEnable.md) | Called when the tool is created. |
| [OnEnterToolMode](TerrainTools.TerrainPaintTool_1.OnEnterToolMode.md) | Called when the tool is activated. |
| [OnExitToolMode](TerrainTools.TerrainPaintTool_1.OnExitToolMode.md) | Called when the tool becomes inactive. |
| [OnInspectorGUI](TerrainTools.TerrainPaintTool_1.OnInspectorGUI.md) | Custom terrain tool OnInspectorGUI callback. |
| [OnPaint](TerrainTools.TerrainPaintTool_1.OnPaint.md) | Custom terrain tool paint callback. |
| [OnRenderBrushPreview](TerrainTools.TerrainPaintTool_1.OnRenderBrushPreview.md) | Use this method to implement custom tool preview and UI behavior that will only render while the mouse is within the SceneView bounds or while you're actively using this tool. |
| [OnSceneGUI](TerrainTools.TerrainPaintTool_1.OnSceneGUI.md) | Custom terrain tool OnSceneGUI callback. |

### Inherited Members

### Static Properties

| Property | Description |
| --- | --- |
| [instance](ScriptableSingleton_1-instance.md) | Gets the instance of the Singleton. Unity creates the Singleton instance when this property is accessed for the first time. If you use the FilePathAttribute, then Unity loads the data on the first access as well. |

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

### Protected Methods

| Method | Description |
| --- | --- |
| [Save](ScriptableSingleton_1.Save.md) | Saves the current state of the ScriptableSingleton. |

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
| [GetFilePath](ScriptableSingleton_1.GetFilePath.md) | Get the file path where this ScriptableSingleton is saved to. |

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
| [OnValidate](ScriptableObject.OnValidate.md) | Editor-only function that Unity calls when the script is loaded or a value changes in the Inspector. |
| [Reset](ScriptableObject.Reset.md) | Reset to default values. |
