---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas.html"
source_sha256: ecdfd704fae9f509faae856486af1a17418406e30f46f9b8cb1d981e274ce434
---

# Canvas

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.UIModule](UnityEngine.UIModule.md)

## Declaration

```csharp

```

### Description

Element that can be used for screen rendering.

Elements on a canvas are rendered AFTER Scene rendering, either from an attached camera or using overlay mode.

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;

// Create a Canvas that holds a Text GameObject.

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject myGO;
        GameObject myText;
        Canvas myCanvas;
        Text text;
        RectTransform rectTransform;

        // Canvas
        myGO = new GameObject();
        myGO.name = "TestCanvas";
        myGO.AddComponent<Canvas>();

        myCanvas = myGO.GetComponent<Canvas>();
        myCanvas.renderMode = RenderMode.ScreenSpaceOverlay;
        myGO.AddComponent<CanvasScaler>();
        myGO.AddComponent<GraphicRaycaster>();

        // Text
        myText = new GameObject();
        myText.transform.parent = myGO.transform;
        myText.name = "wibble";

        text = myText.AddComponent<Text>();
        text.font = (Font)Resources.Load("MyFont");
        text.text = "wobble";
        text.fontSize = 100;

        // Text position
        rectTransform = text.GetComponent<RectTransform>();
        rectTransform.localPosition = new Vector3(0, 0, 0);
        rectTransform.sizeDelta = new Vector2(400, 200);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [additionalShaderChannels](Canvas-additionalShaderChannels.md) | Get or set the mask of additional shader channels to be used when creating the Canvas mesh. |
| [cachedSortingLayerValue](Canvas-cachedSortingLayerValue.md) | Cached calculated value based upon SortingLayerID. |
| [isRootCanvas](Canvas-isRootCanvas.md) | Is this the root Canvas? |
| [normalizedSortingGridSize](Canvas-normalizedSortingGridSize.md) | The normalized grid size that the canvas will split the renderable area into. |
| [overridePixelPerfect](Canvas-overridePixelPerfect.md) | Allows for nested canvases to override pixelPerfect settings inherited from parent canvases. |
| [overrideSorting](Canvas-overrideSorting.md) | Allows for nested canvases to override the Canvas.sortingOrder from parent canvases. |
| [pixelPerfect](Canvas-pixelPerfect.md) | Forces pixel alignment for elements in the canvas. It only applies when Canvas.renderMode is set to Screen Space. |
| [pixelRect](Canvas-pixelRect.md) | Get the render rect for the Canvas. |
| [planeDistance](Canvas-planeDistance.md) | How far away from the camera is the Canvas generated? It only applies when Canvas.renderMode is set to RenderMode.ScreenSpaceCamera. |
| [referencePixelsPerUnit](Canvas-referencePixelsPerUnit.md) | The number of pixels per unit that is considered the default. |
| [renderingDisplaySize](Canvas-renderingDisplaySize.md) | Provides the pixel dimensions of the display area where the UI canvas is rendered. |
| [renderMode](Canvas-renderMode.md) | Is the Canvas in World or Overlay mode? |
| [renderOrder](Canvas-renderOrder.md) | The render order in which the canvas is being emitted to the Scene. (Read Only) |
| [rootCanvas](Canvas-rootCanvas.md) | Returns the Canvas closest to root, by checking through each parent and returning the last canvas found. If no other canvas is found then the canvas will return itself. |
| [scaleFactor](Canvas-scaleFactor.md) | Scales the entire canvas, ensuring it fits the screen. It only applies when Canvas.renderMode is set to Screen Space. |
| [sortingLayerID](Canvas-sortingLayerID.md) | Unique ID of the Canvas' sorting layer. |
| [sortingLayerName](Canvas-sortingLayerName.md) | Name of the Canvas' sorting layer. |
| [sortingOrder](Canvas-sortingOrder.md) | Canvas' order within a sorting layer. |
| [targetDisplay](Canvas-targetDisplay.md) | For Overlay mode, display index on which the UI canvas will appear. |
| [updateRectTransformForStandalone](Canvas-updateRectTransformForStandalone.md) | Should the Canvas size be updated based on the render target when a manual Camera.Render call is performed. |
| [vertexColorAlwaysGammaSpace](Canvas-vertexColorAlwaysGammaSpace.md) | Should the Canvas vertex color always be in gamma space before passing to the UI shaders in linear color space work flow. |
| [worldCamera](Canvas-worldCamera.md) | Camera used for sizing the Canvas when in Screen Space - Camera. Also used as the Camera that events will be sent through for a World Space Canvas. |

### Static Methods

| Method | Description |
| --- | --- |
| [ForceUpdateCanvases](Canvas.ForceUpdateCanvases.md) | Force all canvases to update their content. |
| [GetDefaultCanvasMaterial](Canvas.GetDefaultCanvasMaterial.md) | Returns the default material that can be used for rendering normal elements on the Canvas. |
| [GetETC1SupportedCanvasMaterial](Canvas.GetETC1SupportedCanvasMaterial.md) | Gets or generates the ETC1 Material. |

### Events

| Event | Description |
| --- | --- |
| [preWillRenderCanvases](Canvas-preWillRenderCanvases.md) | Event that is called just before Canvas rendering happens. |
| [willRenderCanvases](Canvas-willRenderCanvases.md) | Event that is called before Canvas is rendered. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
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

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
