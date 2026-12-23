---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DecoratorDrawer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DecoratorDrawer.html"
source_sha256: 8aa02670e345854362186cd13b03131706d40e5b744fd6d688105285026f0cbe
---

# DecoratorDrawer

class in
UnityEditor

/

Inherits from:[GUIDrawer](GUIDrawer.md)

## Declaration

```csharp

```

### Description

Base class to derive custom decorator drawers from.

A DecoratorDrawer is similar to a [PropertyDrawer](PropertyDrawer.md), except that it doesn't draw a property but rather draws decorative elements based purely on the data it gets from its corresponding [PropertyAttribute](PropertyAttribute.md).  
  
Unity uses builtin DecoratorDrawers for the [SpaceAttribute](SpaceAttribute.md) and [HeaderAttribute](HeaderAttribute.md). You can also create your own DecoratorDrawers with matching PropertyAttributes.  
  
Although a DecoratorDrawer conceptually is not meant to be associated with a specific field, its attribute still needs to be placed above a field in the script. However, unlike PropertyDrawer attributes, there can be multiple DecoratorDrawers attributes above the same field. Also unlike PropertyDrawers, if a DecoratorDrawer attribute is placed above a field that is a List or an array, the decorator will only show up once before the array; not for every array element.  
  
**Note**: If you need your decorator drawer to perform cleanup tasks, such as detaching itself from editor events, you can implement the [IDisposable](https://learn.microsoft.com/en-us/dotnet/api/system.idisposable) interface. This interface allows you to define a method that will be invoked when the Editor is being destroyed, giving you the opportunity to handle any necessary cleanup operations.  
  
The example below comes in two scripts.  
  
The first script defines the an example attribute called "ColorSpacer", and then defines a DecoratorDrawer which determines how it should be drawn in the inspector.  
  
The second script is an example MonoBehaviour which uses the ColorSpacer attribute to visually separate two groups of public properties in the inspector.

```csharp
// Name this script "ColorSpacerExample"

using UnityEngine;
using System.Collections;
using UnityEditor;

// This class defines the ColorSpacer attribute, so that
// it can be used in your regular MonoBehaviour scripts:

public class ColorSpacer : PropertyAttribute
{
    public float spaceHeight;
    public float lineHeight;
    public float lineWidth;
    public Color lineColor = Color.red;

    public ColorSpacer(float spaceHeight, float lineHeight, float lineWidth, float r, float g, float b)
    {
        this.spaceHeight = spaceHeight;
        this.lineHeight = lineHeight;
        this.lineWidth = lineWidth;

        // unfortunately we can't pass a color through as a Color object
        // so we pass as 3 floats and make the object here
        this.lineColor = new Color(r, g, b);
    }
}


// This defines how the ColorSpacer should be drawn
// in the inspector, when inspecting a GameObject with
// a MonoBehaviour which uses the ColorSpacer attribute

[CustomPropertyDrawer(typeof(ColorSpacer))]
public class ColorSpacerDrawer : DecoratorDrawer
{
    ColorSpacer colorSpacer
    {
        get { return ((ColorSpacer)attribute); }
    }

    public override float GetHeight()
    {
        return base.GetHeight() + colorSpacer.spaceHeight;
    }

    public override void OnGUI(Rect position)
    {
        // calculate the rect values for where to draw the line in the inspector
        float lineX = (position.x + (position.width / 2)) - colorSpacer.lineWidth / 2;
        float lineY = position.y + (colorSpacer.spaceHeight / 2);
        float lineWidth = colorSpacer.lineWidth;
        float lineHeight = colorSpacer.lineHeight;

        // Draw the line in the calculated place in the inspector
        EditorGUI.DrawRect(new Rect(lineX, lineY, lineWidth, lineHeight), colorSpacer.lineColor);
    }
}
```

And this second script is the one which makes use of the ColorSpacer attribute defined above:

```csharp
using UnityEngine;
using System.Collections;

public class ShowDecoratorDrawerExample : MonoBehaviour
{
    public int a = 1;
    public int b = 2;
    public int c = 3;

    // this shows our custom Decorator Drawer between the groups of properties
    [ColorSpacer(30, 3, 100, 1, 0, 0)]

    public string d = "d";
    public string e = "e";
    public string f = "f";
}
```

The following screenshot illustrates how it looks in the Inspector window:  
  
![](../../StaticFiles/ScriptRefImages/DecoratorDrawer.png)

### Properties

| Property | Description |
| --- | --- |
| [attribute](DecoratorDrawer-attribute.md) | The PropertyAttribute for the decorator. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [CreatePropertyGUI](DecoratorDrawer.CreatePropertyGUI.md) | Override this method to make your own GUI for the property based on UIElements. |
| [GetHeight](DecoratorDrawer.GetHeight.md) | Override this method to specify how tall the GUI for this decorator is in pixels. |
| [OnGUI](DecoratorDrawer.OnGUI.md) | Override this method to make your own GUI for the decorator. See DecoratorDrawer for an example of how to use this. |

### Inherited Members
