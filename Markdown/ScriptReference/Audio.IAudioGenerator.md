---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.IAudioGenerator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.IAudioGenerator.html"
source_sha256: 139609e26423ed82d8c94df2807aeca7199e31c4df2711f6d013d85d9fb84e5c
---

# IAudioGenerator

interface in
UnityEngine.Audio

  

Implements interfaces:[ICapabilities](Audio.GeneratorInstance.ICapabilities.md)

## Declaration

```csharp

```

### Description

Factory for instantiating [GeneratorInstance](Audio.GeneratorInstance.md) to be used internally or from other scripts.

[IAudioGenerator](Audio.IAudioGenerator.md)s do not own any created [GeneratorInstance](Audio.GeneratorInstance.md) instances,
nor should they try to store these for scripting. Instead, the user of the [IAudioGenerator](Audio.IAudioGenerator.md)
should expose the created [GeneratorInstance](Audio.GeneratorInstance.md) through their own API.  
  
   
  
[IAudioGenerator](Audio.IAudioGenerator.md)s are generally implemented on a [MonoBehaviour](MonoBehaviour.md) or a [ScriptableObject](ScriptableObject.md)
to bind together asset/scene management and audio generation tools with a uniform interface.
You can also directly instantiate a [GeneratorInstance](Audio.GeneratorInstance.md) using a [ControlContext](Audio.ControlContext.md) purely in code.  
  
   
  
  
  
 If you want to serialize a reference to a [IAudioGenerator](Audio.IAudioGenerator.md) and have an object picker for
asset / component based factories, use the IAudioGenerator.Serializable utility to store/load these references.
  
  
Additional resources: [AudioSource.generator](AudioSource-generator.md), [AudioSource.generatorInstance](AudioSource-generatorInstance.md)

### Public Methods

| Method | Description |
| --- | --- |
| [CreateInstance](Audio.IAudioGenerator.CreateInstance.md) | Ask this interface to create a GeneratorInstance. |
