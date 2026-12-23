---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/InspectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/InspectorArray.html"
source_sha256: c20cff01013471290f2c3a1dcbe7f349329ad8e7e1d818200967d69ab8169c9d
---

# Use arrays

An array is a collection of values or references of the same type. You can add, remove, and reorder elements in an array, and edit their values.

![A vector array of five elements with X, Y, and Z fields for each element.](../../uploads/Main/ArrayInspector.png)


A vector array of five elements with X, Y, and Z fields for each element.

You can add and remove elements one at a time with the **+** and **-** buttons.

Some arrays have a **Size** field. You can use this field to add or remove multiple elements at once:

- To add elements to the end of the array with the same values as the last element, increase the **Size** value.
- To remove elements from the end of the array, decrease the **Size** value.

**Tip:** When you add an element to the array, the Unity Editor reuses the values of the previous element. To set up an array with similar values, add the first element and then change the array’s size to copy its value to subsequent elements. You can then edit only the values that differ.

To rearrange elements, drag the element headers up or down.

## Additional resources

- [Inspecting scripts](inspecting-scripts.md)
- [ArrayUtility](../ScriptReference/ArrayUtility.md)
