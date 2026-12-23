---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlCreateInstanceMethodAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlCreateInstanceMethodAttribute.html"
source_sha256: 4cd3856091ff6e037b119991739b63e653101d759789b799f8490e32217c428a
---

# UxmlCreateInstanceMethodAttribute

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Declares a method to create instances in place of the default constructor.

Use this to provide custom instance creation logic, such as object pooling or dependency injection.
The method must meet the following requirements:

- Be a static method defined on the element type.
- Have public or internal accessibility.
- Accept no parameters.
- Not be generic.
- Return an instance of the element type (or null to fall back to the default constructor).

If this attribute is not found on the element, the source generator uses the default constructor (`new T()`).
If the method returns null, the source generator uses the default constructor as a fallback.
  
  
The following example uses a custom creation method for object pooling:

```csharp
using UnityEngine.UIElements;
using UnityEngine.Pool;

namespace MyNamespace
{
    [UxmlElement]
    public partial class MyButtonElement : Button
    {
        [UxmlCreateInstanceMethodAttribute]
        public static MyButtonElement CreateInstance()
        {
            return GenericPool<MyButtonElement>.Get();
        }
    }
}
```
