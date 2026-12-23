---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextMesh.html"
source_sha256: eae7dd79920257780f0b44dad155b8fb7890a0902d7fd4f7fc13411050c2b03f
---

# TextMesh

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.TextRenderingModule](UnityEngine.TextRenderingModule.md)

[Switch to Manual](../Manual/class-TextMesh.md "Go to TextMesh Component in the Manual")

## Declaration

```csharp

```

### Description

The TextMesh component allows you to display text in 3D [text mesh component](../Manual/class-TextMesh.md).  
  
This component dynamically generates a mesh that fits the text specified as input, it is great to make world space UI like displaying names above characters like the example below.  
  
Note that Text Mesh Pro is now the preferred solution for creating 3D text as it's more feature complete compared to TextMesh.

Additional resources: [text mesh component](../Manual/class-TextMesh.md).

```csharp
using UnityEngine;

public class CharacterNameTag : MonoBehaviour
{
    public string characterName = "Player";
    public Vector3 nameOffset = new Vector3(0, 2, 0);

    GameObject nameTag;

    void Start()
    {
        // Create a new GameObject for the name tag as a children
        nameTag = new GameObject("NameTag");
        nameTag.transform.SetParent(transform);

        // Add a TextMesh component
        var textMesh = nameTag.AddComponent<TextMesh>();

        // Set text properties and make sure it stays centered.
        textMesh.text = characterName;
        textMesh.fontSize = 32;
        textMesh.characterSize = 0.1f;
        textMesh.anchor = TextAnchor.LowerCenter;
        textMesh.alignment = TextAlignment.Center;
    }

    void Update()
    {
        // Make sure the name tag follows the offset
        nameTag.transform.position = transform.position + nameOffset;

        // Make sure that the name tag is always facing the main camera
        if (Camera.main != null)
            nameTag.transform.rotation = Quaternion.LookRotation(nameTag.transform.position - Camera.main.transform.position);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [alignment](TextMesh-alignment.md) | How lines of text are aligned (Left, Right, Center). |
| [anchor](TextMesh-anchor.md) | Which point of the text shares the position of the Transform. |
| [characterSize](TextMesh-characterSize.md) | The size of each character (This scales the whole text). |
| [color](TextMesh-color.md) | The color used to render the text. |
| [font](TextMesh-font.md) | The Font used. |
| [fontSize](TextMesh-fontSize.md) | The font size to use (for dynamic fonts). |
| [fontStyle](TextMesh-fontStyle.md) | The font style to use (for dynamic fonts). |
| [lineSpacing](TextMesh-lineSpacing.md) | How much space will be in-between lines of text. |
| [offsetZ](TextMesh-offsetZ.md) | How far should the text be offset from the transform.position.z when drawing. |
| [richText](TextMesh-richText.md) | Enable HTML-style tags for Text Formatting Markup. |
| [tabSize](TextMesh-tabSize.md) | How much space will be inserted for a tab '\t' character. This is a multiplum of the 'spacebar' character offset. |
| [text](TextMesh-text.md) | The specified input text to display. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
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
