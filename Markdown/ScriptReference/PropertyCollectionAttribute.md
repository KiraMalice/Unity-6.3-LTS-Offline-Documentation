---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyCollectionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyCollectionAttribute.html"
source_sha256: 0e49cb3dcce51713843cbcaed2e0674d90d473735bd8b0fd4550f99cec6c2f79
---

**Method group is Obsolete**

# PropertyCollectionAttribute

class in
UnityEngine

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Base class to derive custom property attributes for collections from. Use this to create custom attributes for array and list variables in scripts.

A custom attributes can be hooked up with a custom [PropertyDrawer](PropertyDrawer.md) class to control how a script variable with that attribute is shown in the Inspector.

```csharp
using UnityEditor;
using UnityEditor.UIElements;
using UnityEngine;
using UnityEngine.UIElements;

public class Collection : MonoBehaviour
{
    public int before;
    [GreenCollectionDrawer] public int[] collection;
    public int after;
}

public class GreenCollectionDrawerAttribute : PropertyCollectionAttribute { }

[CustomPropertyDrawer(typeof(GreenCollectionDrawerAttribute))]
public class GreenCollectionDrawer : PropertyDrawer
{
    public override VisualElement CreatePropertyGUI(SerializedProperty property)
    {
        return new PropertyField(property)
        {
            style =
            {
                backgroundColor = Color.green
            }
        };
    }
}
```

Additional resources: [PropertyDrawer](PropertyDrawer.md) class.

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
