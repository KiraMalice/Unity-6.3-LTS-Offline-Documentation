---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IStyle.html"
source_sha256: dcaad40ac5c97e3fec751654a4532e119502814f4352879775639b087b94e2af
---

# IStyle

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

This interface provides access to a VisualElement inline style data.

Reading properties from this object will read from the inline style data for this element.
To read the style data computed for the element use [IStyle](UIElements.IStyle.md) interface.
Writing to a property will mask the value coming from USS with the provided value however other properties will still match the values from USS.

### Properties

| Property | Description |
| --- | --- |
| [alignContent](UIElements.IStyle-alignContent.md) | Alignment of the whole area of children on the cross axis if they span over multiple lines in this container. |
| [alignItems](UIElements.IStyle-alignItems.md) | Alignment of children on the cross axis of this container. |
| [alignSelf](UIElements.IStyle-alignSelf.md) | Similar to align-items, but only for this specific element. |
| [aspectRatio](UIElements.IStyle-aspectRatio.md) | Sets a preferred aspect ratio for the box, which will be used in the calculation of auto sizes and some other layout functions. |
| [backgroundColor](UIElements.IStyle-backgroundColor.md) | Background color to paint in the element's box. |
| [backgroundImage](UIElements.IStyle-backgroundImage.md) | Background image to paint in the element's box. |
| [backgroundPositionX](UIElements.IStyle-backgroundPositionX.md) | Background image x position value. |
| [backgroundPositionY](UIElements.IStyle-backgroundPositionY.md) | Background image y position value. |
| [backgroundRepeat](UIElements.IStyle-backgroundRepeat.md) | Background image repeat value. |
| [backgroundSize](UIElements.IStyle-backgroundSize.md) | Background image size value. Transitions are fully supported only when using size in pixels or percentages, such as pixel-to-pixel or percentage-to-percentage transitions. |
| [borderBottomColor](UIElements.IStyle-borderBottomColor.md) | Color of the element's bottom border. |
| [borderBottomLeftRadius](UIElements.IStyle-borderBottomLeftRadius.md) | The radius of the bottom-left corner when a rounded rectangle is drawn in the element's box. |
| [borderBottomRightRadius](UIElements.IStyle-borderBottomRightRadius.md) | The radius of the bottom-right corner when a rounded rectangle is drawn in the element's box. |
| [borderBottomWidth](UIElements.IStyle-borderBottomWidth.md) | Space reserved for the bottom edge of the border during the layout phase. |
| [borderLeftColor](UIElements.IStyle-borderLeftColor.md) | Color of the element's left border. |
| [borderLeftWidth](UIElements.IStyle-borderLeftWidth.md) | Space reserved for the left edge of the border during the layout phase. |
| [borderRightColor](UIElements.IStyle-borderRightColor.md) | Color of the element's right border. |
| [borderRightWidth](UIElements.IStyle-borderRightWidth.md) | Space reserved for the right edge of the border during the layout phase. |
| [borderTopColor](UIElements.IStyle-borderTopColor.md) | Color of the element's top border. |
| [borderTopLeftRadius](UIElements.IStyle-borderTopLeftRadius.md) | The radius of the top-left corner when a rounded rectangle is drawn in the element's box. |
| [borderTopRightRadius](UIElements.IStyle-borderTopRightRadius.md) | The radius of the top-right corner when a rounded rectangle is drawn in the element's box. |
| [borderTopWidth](UIElements.IStyle-borderTopWidth.md) | Space reserved for the top edge of the border during the layout phase. |
| [bottom](UIElements.IStyle-bottom.md) | Bottom distance from the element's box during layout. |
| [color](UIElements.IStyle-color.md) | Color to use when drawing the text of an element. |
| [cursor](UIElements.IStyle-cursor.md) | Mouse cursor to display when the mouse pointer is over an element. |
| [display](UIElements.IStyle-display.md) | Defines how an element is displayed in the layout. |
| [filter](UIElements.IStyle-filter.md) | Filter effects to apply to the element. |
| [flexBasis](UIElements.IStyle-flexBasis.md) | Initial main size of a flex item, on the main flex axis. The final layout might be smaller or larger, according to the flex shrinking and growing determined by the other flex properties. |
| [flexDirection](UIElements.IStyle-flexDirection.md) | Direction of the main axis to layout children in a container. |
| [flexGrow](UIElements.IStyle-flexGrow.md) | Specifies how the item will grow relative to the rest of the flexible items inside the same container. |
| [flexShrink](UIElements.IStyle-flexShrink.md) | Specifies how the item will shrink relative to the rest of the flexible items inside the same container. |
| [flexWrap](UIElements.IStyle-flexWrap.md) | Placement of children over multiple lines if not enough space is available in this container. |
| [fontSize](UIElements.IStyle-fontSize.md) | Font size to draw the element's text, specified in point size. |
| [height](UIElements.IStyle-height.md) | Fixed height of an element for the layout. |
| [justifyContent](UIElements.IStyle-justifyContent.md) | Justification of children on the main axis of this container. |
| [left](UIElements.IStyle-left.md) | Left distance from the element's box during layout. |
| [letterSpacing](UIElements.IStyle-letterSpacing.md) | Increases or decreases the space between characters. |
| [marginBottom](UIElements.IStyle-marginBottom.md) | Space reserved for the bottom edge of the margin during the layout phase. |
| [marginLeft](UIElements.IStyle-marginLeft.md) | Space reserved for the left edge of the margin during the layout phase. |
| [marginRight](UIElements.IStyle-marginRight.md) | Space reserved for the right edge of the margin during the layout phase. |
| [marginTop](UIElements.IStyle-marginTop.md) | Space reserved for the top edge of the margin during the layout phase. |
| [maxHeight](UIElements.IStyle-maxHeight.md) | Maximum height for an element, when it is flexible or measures its own size. |
| [maxWidth](UIElements.IStyle-maxWidth.md) | Maximum width for an element, when it is flexible or measures its own size. |
| [minHeight](UIElements.IStyle-minHeight.md) | Minimum height for an element, when it is flexible or measures its own size. |
| [minWidth](UIElements.IStyle-minWidth.md) | Minimum width for an element, when it is flexible or measures its own size. |
| [opacity](UIElements.IStyle-opacity.md) | Specifies the transparency of an element and of its children. |
| [overflow](UIElements.IStyle-overflow.md) | How a container behaves if its content overflows its own box. |
| [paddingBottom](UIElements.IStyle-paddingBottom.md) | Space reserved for the bottom edge of the padding during the layout phase. |
| [paddingLeft](UIElements.IStyle-paddingLeft.md) | Space reserved for the left edge of the padding during the layout phase. |
| [paddingRight](UIElements.IStyle-paddingRight.md) | Space reserved for the right edge of the padding during the layout phase. |
| [paddingTop](UIElements.IStyle-paddingTop.md) | Space reserved for the top edge of the padding during the layout phase. |
| [position](UIElements.IStyle-position.md) | Element's positioning in its parent container. |
| [right](UIElements.IStyle-right.md) | Right distance from the element's box during layout. |
| [rotate](UIElements.IStyle-rotate.md) | A rotation transformation. |
| [scale](UIElements.IStyle-scale.md) | A scaling transformation. |
| [textOverflow](UIElements.IStyle-textOverflow.md) | The element's text overflow mode. |
| [textShadow](UIElements.IStyle-textShadow.md) | Drop shadow of the text. |
| [top](UIElements.IStyle-top.md) | Top distance from the element's box during layout. |
| [transformOrigin](UIElements.IStyle-transformOrigin.md) | The transformation origin is the point around which a transformation is applied. |
| [transitionDelay](UIElements.IStyle-transitionDelay.md) | Duration to wait before starting a property's transition effect when its value changes. |
| [transitionDuration](UIElements.IStyle-transitionDuration.md) | Time a transition animation should take to complete. |
| [transitionProperty](UIElements.IStyle-transitionProperty.md) | Properties to which a transition effect should be applied. |
| [transitionTimingFunction](UIElements.IStyle-transitionTimingFunction.md) | Determines how intermediate values are calculated for properties modified by a transition effect. |
| [translate](UIElements.IStyle-translate.md) | A translate transformation. |
| [unityBackgroundImageTintColor](UIElements.IStyle-unityBackgroundImageTintColor.md) | Tinting color for the element's backgroundImage. |
| [unityEditorTextRenderingMode](UIElements.IStyle-unityEditorTextRenderingMode.md) | TextElement editor rendering mode. |
| [unityFont](UIElements.IStyle-unityFont.md) | Font to draw the element's text, defined as a Font object. |
| [unityFontDefinition](UIElements.IStyle-unityFontDefinition.md) | Font to draw the element's text, defined as a FontDefinition structure. It takes precedence over -unity-font. |
| [unityFontStyleAndWeight](UIElements.IStyle-unityFontStyleAndWeight.md) | Font style and weight (normal, bold, italic) to draw the element's text. |
| [unityMaterial](UIElements.IStyle-unityMaterial.md) | Custom material to use on the element. |
| [unityOverflowClipBox](UIElements.IStyle-unityOverflowClipBox.md) | Specifies which box the element content is clipped against. |
| [unityParagraphSpacing](UIElements.IStyle-unityParagraphSpacing.md) | Increases or decreases the space between paragraphs. |
| [unitySliceBottom](UIElements.IStyle-unitySliceBottom.md) | Size of the 9-slice's bottom edge when painting an element's background image. |
| [unitySliceLeft](UIElements.IStyle-unitySliceLeft.md) | Size of the 9-slice's left edge when painting an element's background image. |
| [unitySliceRight](UIElements.IStyle-unitySliceRight.md) | Size of the 9-slice's right edge when painting an element's background image. |
| [unitySliceScale](UIElements.IStyle-unitySliceScale.md) | Scale applied to an element's slices. |
| [unitySliceTop](UIElements.IStyle-unitySliceTop.md) | Size of the 9-slice's top edge when painting an element's background image. |
| [unitySliceType](UIElements.IStyle-unitySliceType.md) | Specifies the type of sclicing. |
| [unityTextAlign](UIElements.IStyle-unityTextAlign.md) | Horizontal and vertical text alignment in the element's box. |
| [unityTextAutoSize](UIElements.IStyle-unityTextAutoSize.md) | Overrides any explicit font-size to scale text within the defined minimum and maximum bounds, recalculating as needed to fit its container. |
| [unityTextGenerator](UIElements.IStyle-unityTextGenerator.md) | Switches between Unity's standard and advanced text generator |
| [unityTextOutlineColor](UIElements.IStyle-unityTextOutlineColor.md) | Outline color of the text. |
| [unityTextOutlineWidth](UIElements.IStyle-unityTextOutlineWidth.md) | Outline width of the text. |
| [unityTextOverflowPosition](UIElements.IStyle-unityTextOverflowPosition.md) | The element's text overflow position. |
| [visibility](UIElements.IStyle-visibility.md) | Specifies whether or not an element is visible. |
| [whiteSpace](UIElements.IStyle-whiteSpace.md) | Word wrap over multiple lines if not enough space is available to draw the text of an element. |
| [width](UIElements.IStyle-width.md) | Fixed width of an element for the layout. |
| [wordSpacing](UIElements.IStyle-wordSpacing.md) | Increases or decreases the space between words. |

### Public Methods

| Method | Description |
| --- | --- |
| [Clear](UIElements.IStyle.Clear.md) | Clears inline style properties of the element. |
