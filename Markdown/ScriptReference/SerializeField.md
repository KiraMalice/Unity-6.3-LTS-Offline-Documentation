---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SerializeField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SerializeField.html"
source_sha256: 854ca29916cc175c6399187f43bb2fb7c75cddd5d98098ab09252acd4a2923d0
---

# SerializeField

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Force Unity to serialize a private field.

Unity only serializes public fields by default. To serialize private fields, add the `[SerializeField]` attribute to them.  
  
Unity serializes all your script components, reloads the new assemblies, and recreates your script components from the serialized versions. This serialization is done with an internal Unity serialization system; not with .NET's serialization functionality.  
  
For a full reference of what Unity can serialize, refer to [Serialization rules](../Manual/script-serialization-rules.md).  
  
Additional resources: [SerializeReference](SerializeReference.md)

```csharp
using UnityEngine;

public class SomePerson : MonoBehaviour
{
    //This field gets serialized because it is public.
    public string firstName = "John";

    //This field does not get serialized because it is private.
    private int age = 40;

    //This field gets serialized even though it is private
    //because it has the SerializeField attribute applied.
    [SerializeField]
    private bool hasHealthPotion = true;

    void Start()
    {
        if (hasHealthPotion)
            Debug.Log("Person's first name: " + firstName + " Person's age: " + age);
    }
}
```
