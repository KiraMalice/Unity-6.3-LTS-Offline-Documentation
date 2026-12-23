---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectFactory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectFactory.html"
source_sha256: 8131d7f8622b992daee2def869e412bc6f15384335f6aac2821cc640e8e537a2
---

# ObjectFactory

class in
UnityEditor

## Declaration

```csharp

```

### Description

Use the DefaultObject to create a new UnityEngine.Object in the editor.

The creation process handles Undo registration and applies default values from your project.

### Static Methods

| Method | Description |
| --- | --- |
| [AddComponent](ObjectFactory.AddComponent.md) | Creates a new component and adds it to the specified GameObject. |
| [CreateGameObject](ObjectFactory.CreateGameObject.md) | Creates a new GameObject. |
| [CreateInstance](ObjectFactory.CreateInstance.md) | Create a new instance of the given type. |
| [CreatePrimitive](ObjectFactory.CreatePrimitive.md) | Creates a GameObject primitive with Undo support. The created primitive will have any existing Preset applied to it, see Preset Manager. |
| [PlaceGameObject](ObjectFactory.PlaceGameObject.md) | Place the given GameObject in the Scene View using the same preferences as built-in Unity GameObjects. |

### Events

| Event | Description |
| --- | --- |
| [componentWasAdded](ObjectFactory-componentWasAdded.md) | This is invoked every time a new Component or MonoBehaviour is added to a GameObject using the ObjectFactory. |
