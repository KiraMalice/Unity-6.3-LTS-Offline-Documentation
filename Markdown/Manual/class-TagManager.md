---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-TagManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-TagManager.html"
source_sha256: bf94c449f7b2f29500f44f19c821c0f1a4c76a1154f813f5c3489077bd8353d8
---

# Tags and Layers project settings reference

The **Tags and Layers** settings (main menu: **Edit** > **Project Settings**, then select the **Tags and Layers** category) allows you to set up [Tags](#Tags), [Sorting Layers](#SortingLayers) and [Layers](#Layers).

## Tags

Contains a list of tags in your project. **Tags** are marker values that you can use to identify objects in your project. To add a new tag, select the plus button (+) at the bottom-right of the list, and assign it a name. You can’t rename tags, but can remove them with the minus (-) button at the bottom-right of the list.

## Sorting Layers

Defines the overlay order of Sprites in the 2D system. Sorting Layers are used in conjunction with [Sprite](sprite/sprite-landing.md) graphics. To add or remove a sorting layer, use the plus and minus (+/-) buttons at the bottom-right of the list. To reorder layers, drag the handle on the left-hand side of each layer item.

## Layers

Groups objects that share particular characteristics, primarily to restrict operations such as raycasting or rendering so they only apply to the relevant group of objects. For more information, refer to [Layers](Layers.md). Layers marked as **Builtin Layer** are default layers used by Unity and can’t be edited, while layers marked as **User Layer** can be customized. To customize a User Layer, type a name into its text field. You can’t add more Layers but you can rename them.

## Rendering Layers

Lists the names of Rendering Layers if your project uses the Universal Render Pipeline (URP) or the High Definition Render Pipeline (HDRP). Use Rendering Layers to configure which lights or decals affect which GameObjects. The Built-In Rendering Pipeline doesn’t support Rendering Layers. Refer to the following for more information:

- [Rendering Layers in URP](urp/features/rendering-layers.md)
- [Rendering Layers in HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Rendering-Layers.html)

TagManager
