---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/creating-scripts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/creating-scripts.html"
source_sha256: 7a1145a02c8b72f4bc434fcc156c5aa93ddc5b11784f6b65d2fe3321102cdd04
---

# Create scripts

Scripts let you customize and extend the capabilities of your application with C# code.

Create scripts that derive from Unity’s built-in [`MonoBehaviour`](class-MonoBehaviour.md) class to control the behavior of GameObjects with [components](Components.md). Create scripts that derive from [`ScriptableObject`](class-ScriptableObject.md) to store large amounts of data efficiently in your application. Alternatively, you can start with an empty C# script to develop your own non-Unity classes.

Unlike most other assets, you usually create scripts directly within the Unity Editor.

## Create a script asset

To create a script:

1. In the **Project** window, select the folder where you want to create the script.
2. Navigate to the **Scripting** menu in one of the following ways:
   - From the main menu, go to **Assets** > **Create** > **Scripting**.
   - In the [Project window](ProjectView.md) toolbar, select **Create** (**+**) > **Scripting**.
3. Select the type of script you want to create.
4. Enter a name for the script. For more information about how to name your scripts, refer to [Script file names and namespaces](naming-scripts.md).

Unity creates the script asset and compiles it. To edit the script, double-click it in the **Project** window to open it in your external script editor. To use a `MonoBehaviour` script as a component, attach it to a GameObject.

## Additional resources

- [Script file names and namespaces](naming-scripts.md)
- [MonoBehaviour](class-MonoBehaviour.md)
- [ScriptableObject](class-ScriptableObject.md)
