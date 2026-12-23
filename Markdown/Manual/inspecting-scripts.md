---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/inspecting-scripts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/inspecting-scripts.html"
source_sha256: 7cf2f750ff67d8ffd051ff5d68e6b4b34dcbbd068cbde967a52acf2d097462f7
---

# Scripts in the Inspector window

You can access fields from your script and assign values to them in the **Inspector** window. You can change the value of a script’s fields in the Editor while running in [Play mode](configurable-enter-play-mode.md). This shows the effects of changes directly without having to stop and restart. However, when you exit Play mode, the values of the fields reset to what they were before you entered Play mode.

## Script assets in the Inspector window

When you select a script asset in the **Project** window, the **Inspector** window displays some basic information. You can view the name of the script [assembly](script-compile-order-folders.md) and a preview of the contents of the script.

**Note**: Although the **Inspector** window displays the contents of the script, you can’t edit the contents in the **Inspector** window.

![The script Inspector displaying an example script.](../../uploads/Main/ScriptInspector.png)


The script Inspector displaying an example script.

The script **Inspector** window also displays two buttons:

| Button | Description |
| --- | --- |
| **Open** | Same as double-clicking the script in the **Project** window, which opens the script in the currently configured external script editor. You can configure which external editor Unity uses to open your scripts in the [External Tools section of the Preferences window](preferences-external-tools.md). |
| **Execution Order** | Opens the [Script Execution Order section of the Project Settings window](class-MonoManager.md) where you can configure the order in which Unity executes your scripts. |

## Script components in the Inspector window

You can use any [`MonoBehaviour`](class-MonoBehaviour.md) script as a [component](Components.md), which means you can:

- Attach the script to [GameObjects](GameObjects.md).
- Edit the script’s properties and values in the [Inspector window](UsingTheInspector.md).

The following example code declares a public field called `myName`. When you add this script to a GameObject in your scene, the field becomes visible in the **Inspector** window as a field labeled **My Name**. The default value of `none` declared in the script becomes the default value in the **Inspector** window, which you can change by typing into the field.

```
using UnityEngine;

public class MainPlayer : MonoBehaviour
{
    public string myName = "none";

    void Start()
    {
        Debug.Log("I am alive and my name is " + myName);
    }
}
```

Each GameObject you attach your script component to can have a distinct value for the field.

![A public string field editable in the Inspector window.](../../uploads/Main/EditingVarInspector.png)


A public string field editable in the Inspector window.

Field names are converted to **Inspector** window labels according to the rules described in [Field name to label conversion](inspecting-scripts.md#field-name-label-conversion). These changes affect only the label displayed in the **Inspector** window. In your code, always use the field name.

If you edit the **My Name** value in the **Inspector** window and then enter Play mode, the message in the **Console** window includes the text that you entered.

![A debug message appears in the Unity console, which reads I am alive and my name is Earl.](../../uploads/Main/DebugLogMessage.png)


A debug message appears in the Unity console, which reads “I am alive and my name is Earl”.

## Public and private fields

All `public` fields are editable in the **Inspector** window by default. To prevent a public field from being displayed in the **Inspector** window, add the [`HideInInspector`](../ScriptReference/HideInInspector.md) attribute to it. To make a `private` field editable in the **Inspector** window, add the [`SerializeField`](../ScriptReference/SerializeField.md) attribute to it.

## Object reference fields

In addition to simple types such as `bool`, `string`, and `int`, you can make any field whose type inherits from [`UnityEngine.Object`](class-Object.md) editable in the **Inspector** window. This includes all built-in component types (such as [Transform](class-Transform.md), [AudioSource](class-AudioSource.md), [Camera](class-Camera.md), [Light](class-Light.md)), your own `MonoBehaviour` script types, and many asset types. For information about which field types Unity can serialize and display in the **Inspector** window, refer to [Serialization rules](script-serialization-rules.md).

You can drag objects into fields of script components in the **Inspector** window to assign references to objects. For example, if you create a public `Transform` field in your script and add the script to one GameObject, you can drag another GameObject into that field from the **Inspector** window. You can then access the GameObject at runtime in your script.

The following `Follow` script makes one GameObject follow another:

```
using UnityEngine;

public class Follow : MonoBehaviour
{
    public Transform objectToFollow;
    public float followSpeed = 1;

    void Update()
    {
        // Calculate the distance to the target object and move a small portion of it each frame.
        var delta = objectToFollow.position - transform.position;
        transform.position += delta * Time.deltaTime * followSpeed;
    }
}
```

The script has a public field of type `Transform` which appears in the Editor as an assignable field. You can drag a different GameObject from the **Hierarchy** window into this field, and the Editor assigns a reference to the Transform component attached to that GameObject.

In the following screenshot, the script is on the `Sphere` GameObject, and the `Cube` GameObject is assigned to the **Object To Follow** field through the **Inspector** window.

![The Sphere GameObject has a public field that refers to the Transform of the Cube GameObject.](../../uploads/Main/UnityObjectInspectorField.png)


The Sphere GameObject has a public field that refers to the Transform of the Cube GameObject.

## Default object references

If you define public [Object](../ScriptReference/Object.md) fields that can be [assigned in the Editor](#object-reference-fields) in your `MonoBehaviour` script, you can set up default references for these fields. The default reference fields are visible in the **Inspector** window when you select the script asset in the **Project** window.

![A MonoBehaviour script with three AudioClip fields. The default references for these fields are shown unset.](../../uploads/Main/MonoBehaviourDefaultReferences.png)


A MonoBehaviour script with three AudioClip fields. The default references for these fields are shown unset.

In the previous example, there are three public `AudioClip` fields without default references assigned. You can assign an `AudioClip` to each of these default reference fields.

If you assign default references, Unity applies them when you add your `MonoBehaviour` as a component to a GameObject, or when you reset an existing instance of your `MonoBehaviour` on a GameObject to its default values.

**Note**: There’s no ongoing link between the default references and the references on `MonoBehaviour` instances on GameObjects. If you change the default references, Unity doesn’t update the references on existing GameObjects.

Other types of fields that are editable in the **Inspector** window and that don’t inherit from `UnityEngine.Object` (for example, public `string` or `int` fields) don’t have default reference fields in the **Inspector** window. Instead, they take their default values from the script itself.

## Unassigned reference exceptions

If your code uses a member of a [`UnityEngine.Object`](class-Object.md) field that’s not assigned in the **Inspector** window, Unity throws an exception. In the Editor, Unity throws an [`UnassignedReferenceException`](../ScriptReference/UnassignedReferenceException.md) with a message that names the field and the script that contains it. In a built player, Unity throws a `NullReferenceException`.

`UnassignedReferenceException` doesn’t derive from `NullReferenceException`, so a `catch (NullReferenceException)` block doesn’t catch it in the Editor. To handle an unassigned field, check whether the field is `null` before you use it, as shown in the following example:

```
using UnityEngine;

public class LightColorSetter : MonoBehaviour
{
    // Assign this field in the Inspector window.
    public Light myLight; 
    void Start()
    {
        if (myLight == null)
        {
            Debug.Log("myLight isn't set in the Inspector window.");
            return;
        }
        myLight.color = Color.yellow;
    }
}
```

In this example, `myLight` is a `Light` field that you need to set in the **Inspector** window. If you don’t set it, the `null` check is `true`, and the code logs a message that reminds you to set the field instead of throwing an exception.

## Field name to label conversion

Unity converts C# field names to labels in the **Inspector** window according to a set of rules. For example, Unity converts the field names in the previous examples from `myName` to **My Name**, and from `objectToFollow` to **Object To Follow**. The rules are as follows:

- Remove an `m_` or `_` prefix.
- Remove a `k` prefix if an uppercase letter follows it, for example `kMaxSpeed`.
- Capitalize the first letter.
- Add a space between lowercase and uppercase characters.
- Add a space between an acronym and an uppercase character at the beginning of the next word.

Unity doesn’t apply these rules to some special cases, such as `iPad` or `x64`.

## Additional resources

- [Introduction to components](Components.md)
- [Inspector window reference](UsingTheInspector.md)
- [Script serialization](script-serialization.md)
