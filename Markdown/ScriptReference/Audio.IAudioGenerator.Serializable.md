---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.IAudioGenerator.Serializable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.IAudioGenerator.Serializable.html"
source_sha256: e07fc718b42312fbed467aaa042029393ddc64f708214210e0d776cd3ad14f59
---

# Serializable

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

A helper struct that allows you to object select and serialize a reference to any UnityEngine.Object,
[MonoBehaviour](MonoBehaviour.md) or [ScriptableObject](ScriptableObject.md) that implements [IAudioGenerator](Audio.IAudioGenerator.md).

Interface references are not directly serializable in user scripts if they are implemented on a UnityEngine.Object,
even if using [SerializeReference](SerializeReference.md).
This helper struct additionally provides a [PropertyDrawer](PropertyDrawer.md) giving a UI with an object field properly scoped to
[IAudioGenerator](Audio.IAudioGenerator.md) objects.

### Properties

| Property | Description |
| --- | --- |
| [definition](Audio.IAudioGenerator.Serializable-definition.md) | Get and Set the serialized object as a IAudioGenerator. |

### Constructors

| Constructor | Description |
| --- | --- |
| [IAudioGenerator.Serializable](Audio.IAudioGenerator.Serializable-ctor.md) | Construct this serializable struct with an initial IAudioGenerator value. |

### Public Methods

| Method | Description |
| --- | --- |
| [Get](Audio.IAudioGenerator.Serializable.Get.md) | A type-safe helper method that retrieves the internal value. |
| [Set](Audio.IAudioGenerator.Serializable.Set.md) | A type-safe helper method that sets the internal value. |
