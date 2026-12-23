---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.UIElementsModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.UIElementsModule.html"
source_sha256: 90bf100c4e9a53bd40bf386dc6298d192dee04a226230ad9c4a52a75eafa8071
---

# UnityEngine.UIElementsModule

## Declaration

```csharp

```

### Description

The UIElements module implements the UIElements retained mode UI framework.

### Classes

| Class | Description |
| --- | --- |
| [AbstractGenericMenu](UIElements.AbstractGenericMenu.md) | Base class for menu functionality. |
| [AbstractProgressBar](UIElements.AbstractProgressBar.md) | Abstract base class for the ProgressBar. |
| [AlignmentUtils](UIElements.AlignmentUtils.md) | Static class containing utility methods for aligning visual elements. |
| [AttachToPanelEvent](UIElements.AttachToPanelEvent.md) | Event sent after an element is added to an element that is a descendant of a panel. |
| [BackgroundPropertyHelper](UIElements.BackgroundPropertyHelper.md) | Helper to convert between background properties and ScaleMode. |
| [BaseBoolField](UIElements.BaseBoolField.md) | A BaseBoolField is a clickable element that represents a boolean value. |
| [BaseCompositeField<T0,T1,T2>](UIElements.BaseCompositeField_3.md) | This is the base class for the composite fields. |
| [BaseField<T0>](UIElements.BaseField_1.md) | Abstract base class for controls.A BaseField is a base class for field elements like TextField and IntegerField. To align a BaseField element automatically with other fields in an Inspector window, use the .unity-base-field\_\_aligned USS class. This style class is designed for use with Inspector elements like PropertyField, which has the style class by default. However, if you manually add a child BaseField element to a PropertyField, you must add the style class manually.When the style class is present, the field automatically calculates the label width to align with other fields in the Inspector window. If there are IMGUI fields present, UI Toolkit fields are aligned with them for consistency and compatibility. |
| [BaseFieldMouseDragger](UIElements.BaseFieldMouseDragger.md) | Provides the base class for field mouse draggers. |
| [BaseListView](UIElements.BaseListView.md) | Base class for a list view, a vertically scrollable area that links to, and displays, a list of items. |
| [BaseListViewController](UIElements.BaseListViewController.md) | Base collection list view controller. View controllers of this type are meant to take care of data virtualized by any BaseListView inheritor. |
| [BasePopupField<T0,T1>](UIElements.BasePopupField_2.md) | This is the base class for all the popup field elements. TValue and TChoice can be different, see MaskField, or the same, see PopupField |
| [BaseSlider<T0>](UIElements.BaseSlider_1.md) | This is a base class for the Slider fields. |
| [BaseTreeView](UIElements.BaseTreeView.md) | Base class for a tree view, a vertically scrollable area that links to, and displays, a list of items organized in a tree. |
| [BaseTreeViewController](UIElements.BaseTreeViewController.md) | Base collection tree view controller. View controllers of this type are meant to take care of data virtualized by any BaseTreeView inheritor. |
| [BaseVerticalCollectionView](UIElements.BaseVerticalCollectionView.md) | Base class for controls that display virtualized vertical content inside a scroll view. |
| [BindableElement](UIElements.BindableElement.md) | Element that can be bound to a property. For more information, refer to UXML element BindableElement. |
| [Binding](UIElements.Binding.md) | Base class for defining a binding. |
| [BlurEvent](UIElements.BlurEvent.md) | Event sent immediately after an element has lost focus. This event trickles down and does not bubbles up. |
| [BoundsField](UIElements.BoundsField.md) | A Bounds editor field. For more information, refer to UXML element BoundsField. |
| [BoundsIntField](UIElements.BoundsIntField.md) | A BoundsInt field. For more information, refer to UXML element BoundsIntField. |
| [Box](UIElements.Box.md) | Styled visual element to match the IMGUI Box Style. For more information, refer to UXML element Box. |
| [Button](UIElements.Button.md) | Represents an interactive UI button element. |
| [CallbackEventHandler](UIElements.CallbackEventHandler.md) | Interface for classes capable of having callbacks to handle events. |
| [ChangeEvent<T0>](UIElements.ChangeEvent_1.md) | Sends an event when a value in a field changes. |
| [Clickable](UIElements.Clickable.md) | Manipulator that tracks pointer events on an element and callbacks when the elements is clicked. |
| [ClickEvent](UIElements.ClickEvent.md) | This event is sent when the left mouse button is clicked. |
| [CollectionViewController](UIElements.CollectionViewController.md) | Base collection view controller. View controllers are meant to take care of data virtualized by any BaseVerticalCollectionView inheritor. |
| [Column](UIElements.Column.md) | Represents a column in multi-column views such as multi-column list view or multi-column tree view. Provides the properties to define how user interacts with a column in a multi-column view, how its data and the data of each cell in this column are represented. |
| [Columns](UIElements.Columns.md) | Represents a collection of columns. |
| [CommandEventBase<T0>](UIElements.CommandEventBase_1.md) | Base class for command events. |
| [ContextClickEvent](UIElements.ContextClickEvent.md) | The event sent when clicking the right mouse button. |
| [ContextualMenuManager](UIElements.ContextualMenuManager.md) | Use this class to display a contextual menu. |
| [ContextualMenuManipulator](UIElements.ContextualMenuManipulator.md) | Manipulator that displays a contextual menu when the user clicks the right mouse button or presses the menu key on the keyboard. |
| [ContextualMenuPopulateEvent](UIElements.ContextualMenuPopulateEvent.md) | The event sent when a contextual menu requires menu items. The event trickles down and bubbles up. |
| [ConverterGroup](UIElements.ConverterGroup.md) | A type to hold information about a conversion registry used locally on bindings. |
| [ConverterGroups](UIElements.ConverterGroups.md) | Provides a set of static methods to register and use converter groups and registers a set of global converters. ConverterGroup. DataBinding. |
| [CustomBinding](UIElements.CustomBinding.md) | Base class for general purpose binding extensibility. |
| [CustomStyleResolvedEvent](UIElements.CustomStyleResolvedEvent.md) | Event sent after the custom style properties of a VisualElement have been resolved. |
| [DataBinding](UIElements.DataBinding.md) | Binding type that enables data synchronization between a property of a data source and a property of a VisualElement. |
| [DefaultMultiColumnTreeViewController<T0>](UIElements.DefaultMultiColumnTreeViewController_1.md) | Default implementation of a MultiColumnTreeViewController. |
| [DefaultTreeViewController<T0>](UIElements.DefaultTreeViewController_1.md) | Default implementation of a TreeViewController. |
| [DetachFromPanelEvent](UIElements.DetachFromPanelEvent.md) | Event sent just before an element is detached from its parent, if the parent is the descendant of a panel. |
| [DoubleField](UIElements.DoubleField.md) | Makes a text field for entering doubles. |
| [DragAndDropData](UIElements.DragAndDropData.md) | Data stored during drag-and-drop operations, enabling information to be carried throughout the process. |
| [DragAndDropEventBase<T0>](UIElements.DragAndDropEventBase_1.md) | Base class for drag and drop events. |
| [DragEnterEvent](UIElements.DragEnterEvent.md) | Use the DragEnterEvent class to manage events that occur when dragging enters an element or one of its descendants. The DragEnterEvent does not trickle down and does not bubble up. |
| [DragExitedEvent](UIElements.DragExitedEvent.md) | The event sent to a dragged element when the drag and drop process ends. |
| [DragLeaveEvent](UIElements.DragLeaveEvent.md) | Use the DragLeaveEvent class to manage events sent when dragging leaves an element or one of its descendants. The DragLeaveEvent does not trickle down and does not bubble up. |
| [DragPerformEvent](UIElements.DragPerformEvent.md) | The event sent to an element when another element is dragged and dropped on the element. |
| [DragUpdatedEvent](UIElements.DragUpdatedEvent.md) | The event sent when the element being dragged enters a possible drop target. |
| [DropdownField](UIElements.DropdownField.md) | A control that allows the user to pick a choice from a list of options. For more information, refer to UXML element DropdownField. |
| [DropdownMenu](UIElements.DropdownMenu.md) | Represents a dropdown menu, similar to the menus seen in most Operating Systems (OS) and across the Unity Editor. |
| [DropdownMenuAction](UIElements.DropdownMenuAction.md) | Represents a menu action item. |
| [DropdownMenuEventInfo](UIElements.DropdownMenuEventInfo.md) | Provides information about the event that caused the dropdown menu to display. |
| [DropdownMenuItem](UIElements.DropdownMenuItem.md) | Represents an item in a dropdown menu. |
| [DropdownMenuSeparator](UIElements.DropdownMenuSeparator.md) | Provides a separator menu item. |
| [DynamicAtlasSettings](UIElements.DynamicAtlasSettings.md) | Contains the settings used by the dynamic atlas system. |
| [Easing](UIElements.Experimental.Easing.md) | A collection of easing curves to be used with ValueAnimations. |
| [EnumField](UIElements.EnumField.md) | Makes a dropdown for switching between enum values. For more information, refer to UXML element EnumField. |
| [EventBase](UIElements.EventBase.md) | The base class for all UIElements events. The class implements IDisposable to ensure proper release of the event from the pool and of any unmanaged resources, when necessary. |
| [EventBase<T0>](UIElements.EventBase_1.md) | Generic base class for events, implementing event pooling and automatic registration to the event type system. |
| [EventDispatcher](UIElements.EventDispatcher.md) | Dispatches events to a IPanel. |
| [EventInterestAttribute](UIElements.EventInterestAttribute.md) | Optional attribute on overrides of CallbackEventHandler.HandleEventBubbleUp and CallbackEventHandler.HandleEventTrickleDown. Use this attribute to specify all the event types used by the method override. The event dispatcher can then safely skip events not needed for this method if they are identified internally as valid candidates for performance optimizations. |
| [ExecuteCommandEvent](UIElements.ExecuteCommandEvent.md) | This event is sent by the Editor when an element in the panel should execute a command. |
| [FieldMouseDragger<T0>](UIElements.FieldMouseDragger_1.md) | Provides dragging on a visual element to change a value field. |
| [FilterFunctionDefinition](UIElements.FilterFunctionDefinition.md) | Represents a filter function definition that holds the parameters and effects of a filter. |
| [FloatField](UIElements.FloatField.md) | Makes a text field for entering a float. For more information, refer to UXML element FloatField. |
| [Focusable](UIElements.Focusable.md) | Base class for objects that can get the focus. |
| [FocusChangeDirection](UIElements.FocusChangeDirection.md) | Base class for defining in which direction the focus moves in a focus ring. |
| [FocusController](UIElements.FocusController.md) | Class in charge of managing the focus inside a Panel. |
| [FocusEvent](UIElements.FocusEvent.md) | Event sent immediately after an element has gained focus. This event trickles down and does not bubbles up. |
| [FocusEventBase<T0>](UIElements.FocusEventBase_1.md) | Base class for focus related events. |
| [FocusInEvent](UIElements.FocusInEvent.md) | Event sent immediately before an element gains focus. This event trickles down and bubbles up. |
| [FocusOutEvent](UIElements.FocusOutEvent.md) | Event sent immediately before an element loses focus. This event trickles down and bubbles up. |
| [Foldout](UIElements.Foldout.md) | A Foldout control is a collapsible section of a user interface. When toggled, it expands or collapses, which hides or reveals the elements it contains. |
| [GenericDropdownMenu](UIElements.GenericDropdownMenu.md) | GenericDropdownMenu allows you to display contextual menus with default textual options or any VisualElement. |
| [GeometryChangedEvent](UIElements.GeometryChangedEvent.md) | This event is sent after layout calculations, when the position or the dimension of an element changes. |
| [GroupBox](UIElements.GroupBox.md) | This is an enclosing container for a group of IGroupBoxOption. All group options within this container will interact together to allow a single selection, using the DefaultGroupManager. Default options are RadioButton, but users can provide other implementations. If no IGroupBox is found in the hierarchy, the default container will be the panel. |
| [Hash128Field](UIElements.Hash128Field.md) | Makes a field for editing an Hash128. For more information, refer to UXML element Hash128Field. |
| [HelpBox](UIElements.HelpBox.md) | Makes a help box with a message to the user. For more information, refer to UXML element HelpBox. |
| [IBindingExtensions](UIElements.IBindingExtensions.md) | Extensions methods to provide additional IBindable functionality. |
| [Image](UIElements.Image.md) | A VisualElement representing a source texture. |
| [IMGUIContainer](UIElements.IMGUIContainer.md) | Element that draws IMGUI content in the editor. For more information, refer to UXML element IMGUIContainer. |
| [IMGUIEvent](UIElements.IMGUIEvent.md) | Class used to send a IMGUI event that has no equivalent UIElements event. |
| [ImmediateModeElement](UIElements.ImmediateModeElement.md) | VisualElement that can implement custom immediate mode rendering. |
| [INotifyValueChangedExtensions](UIElements.INotifyValueChangedExtensions.md) | INotifyValueChangedExtensions is a set of extension methods useful for objects implementing INotifyValueChanged\_1. |
| [InputEvent](UIElements.InputEvent.md) | Sends an event when text from a TextField changes. |
| [InputSystemEventSystem](UIElements.InputSystem.InputSystemEventSystem.md) | Handles input and sending events to UIElements Panel through use of Unity's Input System package. |
| [IntegerField](UIElements.IntegerField.md) | Makes a text field for entering an integer. For more information, refer to UXML element LongField. |
| [KeyboardEventBase<T0>](UIElements.KeyboardEventBase_1.md) | This is the base class for keyboard events. |
| [KeyboardNavigationManipulator](UIElements.KeyboardNavigationManipulator.md) | Provides a default implementation for translating input device specific events to higher level navigation operations as commonly possible with a keyboard. |
| [KeyDownEvent](UIElements.KeyDownEvent.md) | This event is sent when a key is pressed. |
| [KeyUpEvent](UIElements.KeyUpEvent.md) | This event is sent when a pressed key is released. |
| [Label](UIElements.Label.md) | Provides an Element displaying text. For more information, refer to UXML element Label. |
| [ListView](UIElements.ListView.md) | A ListView is a vertically scrollable area that links to, and displays, a list of items. |
| [ListViewController](UIElements.ListViewController.md) | List view controller. View controllers of this type are meant to take care of data virtualized by any ListView inheritor. |
| [LongField](UIElements.LongField.md) | Makes a text field for entering long integers. For more information, refer to UXML element LongField. |
| [Manipulator](UIElements.Manipulator.md) | Base class for all Manipulator implementations. |
| [MeshGenerationContext](UIElements.MeshGenerationContext.md) | Provides methods for generating a visual element's visual content during the VisualElement.generateVisualContent callback. |
| [MeshWriteData](UIElements.MeshWriteData.md) | Represents the vertex and index data allocated for drawing the content of a VisualElement. |
| [MinMaxSlider](UIElements.MinMaxSlider.md) | A min/max slider containing a representation of a range. For more information, refer to UXML element MinMaxSlider. |
| [MouseCaptureController](UIElements.MouseCaptureController.md) | Class that manages capturing mouse events. |
| [MouseCaptureEvent](UIElements.MouseCaptureEvent.md) | Event sent after a handler starts capturing the mouse. |
| [MouseCaptureEventBase<T0>](UIElements.MouseCaptureEventBase_1.md) | Event sent when the handler capturing the mouse changes. |
| [MouseCaptureOutEvent](UIElements.MouseCaptureOutEvent.md) | Event sent before a handler stops capturing the mouse. |
| [MouseDownEvent](UIElements.MouseDownEvent.md) | This event is sent when a mouse button is pressed. |
| [MouseEnterEvent](UIElements.MouseEnterEvent.md) | Event sent when the mouse pointer enters an element or one of its descendent elements. The event trickles down but does not bubble up. |
| [MouseEnterWindowEvent](UIElements.MouseEnterWindowEvent.md) | Event sent when the mouse pointer enters a window. The event bubbles up but does not trickle down. |
| [MouseEventBase<T0>](UIElements.MouseEventBase_1.md) | The base class for mouse events. |
| [MouseLeaveEvent](UIElements.MouseLeaveEvent.md) | Event sent when the mouse pointer exits an element and all its descendent elements. The event trickles down but does not bubble up. |
| [MouseLeaveWindowEvent](UIElements.MouseLeaveWindowEvent.md) | Event sent when the mouse pointer exits a window. The event bubbles up but does not trickle down. |
| [MouseManipulator](UIElements.MouseManipulator.md) | MouseManipulators have a list of activation filters. |
| [MouseMoveEvent](UIElements.MouseMoveEvent.md) | This event is sent when the mouse moves. |
| [MouseOutEvent](UIElements.MouseOutEvent.md) | Event sent when the mouse pointer exits an element. The event trickles down and bubbles up. |
| [MouseOverEvent](UIElements.MouseOverEvent.md) | Event sent when the mouse pointer enters an element. The event trickles down and bubbles up. |
| [MouseUpEvent](UIElements.MouseUpEvent.md) | This event is sent when a mouse button is released. |
| [MultiColumnController](UIElements.MultiColumnController.md) | The default controller for a multi column view. Takes care of adding the MultiColumnCollectionHeader and reacting to the various callbacks. |
| [MultiColumnListView](UIElements.MultiColumnListView.md) | A list view with multi column support. For more information, refer to MultiColumnListView. |
| [MultiColumnListViewController](UIElements.MultiColumnListViewController.md) | Multi-column list view controller. View controllers of this type are meant to take care of data virtualized by any MultiColumnListView inheritor. |
| [MultiColumnTreeView](UIElements.MultiColumnTreeView.md) | A tree view with multi column support. For more information, refer to MultiColumnTreeView. |
| [MultiColumnTreeViewController](UIElements.MultiColumnTreeViewController.md) | Multi-column tree view controller. View controllers of this type are meant to take care of data virtualized by any MultiColumnTreeView inheritor. |
| [NavigationCancelEvent](UIElements.NavigationCancelEvent.md) | Event sent when the user presses the cancel button. |
| [NavigationEventBase<T0>](UIElements.NavigationEventBase_1.md) | Navigation events abstract base class. By default, navigation events trickle down and bubble up. Disabled elements won't receive these events. |
| [NavigationMoveEvent](UIElements.NavigationMoveEvent.md) | Event typically sent when the user presses the D-pad, moves a joystick or presses the arrow keys. |
| [NavigationSubmitEvent](UIElements.NavigationSubmitEvent.md) | Event sent when the user presses the submit button. |
| [Painter2D](UIElements.Painter2D.md) | Object to draw 2D vector graphics. |
| [PanelChangedEventBase<T0>](UIElements.PanelChangedEventBase_1.md) | Abstract base class for events notifying of a panel change. |
| [PanelExtensions](UIElements.PanelExtensions.md) | Provides extension methods for Panel utilities. |
| [PanelInputConfiguration](UIElements.PanelInputConfiguration.md) | Configures how input is routed to Panels in runtime. If no Input Configuration component is active, default configurations are used. |
| [PanelSettings](UIElements.PanelSettings.md) | Defines a Panel Settings asset that instantiates a panel at runtime. The panel makes it possible for Unity to display UXML-file based UI in the Game view. |
| [PanelTextSettings](UIElements.PanelTextSettings.md) | Represents text rendering settings for a specific UI panel. PanelSettings.textSettings |
| [PointerCancelEvent](UIElements.PointerCancelEvent.md) | This event is sent when pointer interaction is cancelled. |
| [PointerCaptureEvent](UIElements.PointerCaptureEvent.md) | Event sent when a pointer is captured by a VisualElement. |
| [PointerCaptureEventBase<T0>](UIElements.PointerCaptureEventBase_1.md) | Base class for pointer capture events and mouse capture events. |
| [PointerCaptureHelper](UIElements.PointerCaptureHelper.md) | A static class to capture and release pointers. |
| [PointerCaptureOutEvent](UIElements.PointerCaptureOutEvent.md) | Event sent when a VisualElement releases a pointer. |
| [PointerDownEvent](UIElements.PointerDownEvent.md) | Sends when a pointer is pressed inside a visual element. |
| [PointerDownLinkTagEvent](UIElements.Experimental.PointerDownLinkTagEvent.md) | This event is sent when a pointer is pressed on a Link tag. |
| [PointerEnterEvent](UIElements.PointerEnterEvent.md) | This event is sent when a pointer enters a VisualElement or one of its descendants. The event does not trickle down and does not bubble up. |
| [PointerEventBase<T0>](UIElements.PointerEventBase_1.md) | Base class for all pointer-related events. |
| [PointerId](UIElements.PointerId.md) | A static class that holds pointer ID values. |
| [PointerLeaveEvent](UIElements.PointerLeaveEvent.md) | This event is sent when a pointer exits an element and all of its descendants. The event does not trickle down and does not bubble up. |
| [PointerManipulator](UIElements.PointerManipulator.md) | PointerManipulators have a list of activation filters. |
| [PointerMoveEvent](UIElements.PointerMoveEvent.md) | This event is sent when a pointer changes state. |
| [PointerMoveLinkTagEvent](UIElements.Experimental.PointerMoveLinkTagEvent.md) | This event is sent when a pointer changes state on a link tag. |
| [PointerOutEvent](UIElements.PointerOutEvent.md) | This event is sent when a pointer exits an element. The event trickles down and bubbles up. |
| [PointerOutLinkTagEvent](UIElements.Experimental.PointerOutLinkTagEvent.md) | This event is sent when a pointer exits a link tag. |
| [PointerOverEvent](UIElements.PointerOverEvent.md) | This event is sent when a pointer enters an element. The event trickles down and bubbles up. |
| [PointerOverLinkTagEvent](UIElements.Experimental.PointerOverLinkTagEvent.md) | This event is sent when a pointer enters a link tag. |
| [PointerType](UIElements.PointerType.md) | A static class that holds pointer type values. |
| [PointerUpEvent](UIElements.PointerUpEvent.md) | This event is sent when a pointer's last pressed button is released. |
| [PointerUpLinkTagEvent](UIElements.Experimental.PointerUpLinkTagEvent.md) | This event is sent when a pointer's last pressed button is released on a link tag. |
| [PopupField<T0>](UIElements.PopupField_1.md) | Generic popup selection field. |
| [PopupWindow](UIElements.PopupWindow.md) | Styled visual text element. This element doesn't have any functionality. It's just a container with a border and a title, rather than a window or popup. For more information, refer to UXML element PopupWindow. |
| [ProgressBar](UIElements.ProgressBar.md) | A control that displays the progress between a lower and upper bound value. For more information, refer to UXML element ProgressBar. |
| [RadioButton](UIElements.RadioButton.md) | A control that allows users to select a single option inside a RadioButtonGroup. For more information, refer to UXML element RadioButton. |
| [RadioButtonGroup](UIElements.RadioButtonGroup.md) | A control that allows single selection out of a logical group of RadioButton elements. Selecting one will deselect the others. For more information, refer to UXML element RadioButtonGroup. |
| [RectField](UIElements.RectField.md) | A Rect field. For more information, refer to UXML element RectField. |
| [RectIntField](UIElements.RectIntField.md) | A RectInt field. For more information, refer to UXML element RectIntField. |
| [RegisterUxmlCacheAttribute](UIElements.RegisterUxmlCacheAttribute.md) | Attribute allowing the UXML registry to more efficiently retrieve the UXML description data. |
| [RepeatButton](UIElements.RepeatButton.md) | A button that executes an action repeatedly while it is pressed. For more information, refer to UXML element RepeatButton. |
| [RuntimePanelUtils](UIElements.RuntimePanelUtils.md) | A collection of static methods that provide simple World, Screen, and Panel coordinate transformations. |
| [Scroller](UIElements.Scroller.md) | A vertical or horizontal scrollbar. For more information, refer to UXML element Scroller. |
| [ScrollView](UIElements.ScrollView.md) | Displays its contents inside a scrollable frame. For more information, refer to the ScrollView user manual page. |
| [Slider](UIElements.Slider.md) | A slider containing floating point values. |
| [SliderInt](UIElements.SliderInt.md) | A slider containing Integer discrete values. For more information, refer to UXML element SliderInt. |
| [SortColumnDescription](UIElements.SortColumnDescription.md) | This represents a description on what column to sort and in which order. |
| [SortColumnDescriptions](UIElements.SortColumnDescriptions.md) | This represents a collection or SortColumnDescriptions in multi SortColumnDescription views. |
| [StyleSheet](UIElements.StyleSheet.md) | Style sheets are applied to visual elements in order to control the layout and visual appearance of the user interface. |
| [Tab](UIElements.Tab.md) | Creates a tab to organize content on different screens. |
| [TabView](UIElements.TabView.md) | Creates a tab view that groups a one or more Tab elements. |
| [TemplateContainer](UIElements.TemplateContainer.md) | Represents the root VisualElement of UXML file. |
| [TextElement](UIElements.TextElement.md) | Use this as the super class if you are declaring a custom VisualElement that displays text. For example, Button or Label use this as their base class. For more information, refer to UXML element TextElement. |
| [TextField](UIElements.TextField.md) | A TextField accepts and displays text input. For more information, refer to UXML element TextField. |
| [TextInputBaseField<T0>](UIElements.TextInputBaseField_1.md) | Abstract base class used for all text-based fields. |
| [TextValueField<T0>](UIElements.TextValueField_1.md) | Base class for text fields. |
| [ThemeStyleSheet](UIElements.ThemeStyleSheet.md) | Represents a style sheet that's assembled from other style sheets. |
| [Toggle](UIElements.Toggle.md) | A Toggle is a clickable element that represents a boolean value. |
| [ToggleButtonGroup](UIElements.ToggleButtonGroup.md) | A control that allows single or multiple selection out of a logical group of Button elements. |
| [ToggleButtonGroupStatePropertiesAttribute](UIElements.ToggleButtonGroupStatePropertiesAttribute.md) | Defines how a serialized ToggleButtonGroupState will be initialized in the inspector. |
| [TooltipEvent](UIElements.TooltipEvent.md) | Event sent to find the first VisualElement that displays a tooltip. |
| [TransitionCancelEvent](UIElements.TransitionCancelEvent.md) | Event sent when a transition is canceled. |
| [TransitionEndEvent](UIElements.TransitionEndEvent.md) | Event sent at the completion of the transition. In the case where a transition is removed before completion then the event will not fire. |
| [TransitionEventBase<T0>](UIElements.TransitionEventBase_1.md) | Transition events abstract base class. |
| [TransitionRunEvent](UIElements.TransitionRunEvent.md) | Event sent when a transition is created (i.e. added to the set of running transitions). |
| [TransitionStartEvent](UIElements.TransitionStartEvent.md) | Event sent when a transition's delay phase ends. |
| [TreeView](UIElements.TreeView.md) | A TreeView is a vertically scrollable area that links to, and displays, a list of items organized in a tree. |
| [TreeViewController](UIElements.TreeViewController.md) | Tree view controller. View controllers of this type are meant to take care of data virtualized by any TreeView inheritor. |
| [TreeViewExpansionChangedArgs](UIElements.TreeViewExpansionChangedArgs.md) | A data structure for the tree view item expansion event. |
| [TwoPaneSplitView](UIElements.TwoPaneSplitView.md) | A SplitView that contains two resizable panes. One pane is fixed-size while the other pane has flex-grow style set to 1 to take all remaining space. The border between the panes is draggable to resize both panes. Both horizontal and vertical modes are supported. Requires exactly two child elements to operate. |
| [TypedUxmlAttributeDescription<T0>](UIElements.TypedUxmlAttributeDescription_1.md) | Base class for all the UXML specific attributes. |
| [UIDocument](UIElements.UIDocument.md) | Defines a Component that connects VisualElements to GameObjects. |
| [UIRenderer](UIElements.UIRenderer.md) | A renderer Component that should be added next to a UIDocument Component to allow world-space rendering. This Component is added automatically by the UIDocument when the PanelSettings asset is configured in world-space. |
| [UnsignedIntegerField](UIElements.UnsignedIntegerField.md) | Makes a text field for entering an unsigned integer. For more information, refer to UXML element UnsignedIntegerField. |
| [UnsignedLongField](UIElements.UnsignedLongField.md) | Makes a text field for entering unsigned long integers. For more information, refer to UXML element UnsignedLongField. |
| [UQuery](UIElements.UQuery.md) | UQuery is a set of extension methods allowing you to select individual or collection of visualElements inside a complex hierarchy. See UQuery manual page for further information. |
| [UQueryExtensions](UIElements.UQueryExtensions.md) | UQuery is a set of extension methods allowing you to select individual or collection of visualElements inside a complex hierarchy. For more information, refer to Find visual elements with UQuery. |
| [UxmlAssetAttributeDescription<T0>](UIElements.UxmlAssetAttributeDescription_1.md) | Describes a UXML Object attribute referencing an asset in the project. In UXML, this is referenced as a string URI. |
| [UxmlAttributeAttribute](UIElements.UxmlAttributeAttribute.md) | Declares that a field or property is associated with a UXML attribute. Convenience overload, shorthand for Query<T>.Build().First(). |
| [UxmlAttributeDescription](UIElements.UxmlAttributeDescription.md) | Base class for describing an XML attribute. |
| [UxmlBoolAttributeDescription](UIElements.UxmlBoolAttributeDescription.md) | Describes a UXML bool attribute. |
| [UxmlChildElementDescription](UIElements.UxmlChildElementDescription.md) | Describe an allowed child element for an element. |
| [UxmlColorAttributeDescription](UIElements.UxmlColorAttributeDescription.md) | Describes a UXML attribute representing a Color as a string. |
| [UxmlCreateInstanceMethodAttribute](UIElements.UxmlCreateInstanceMethodAttribute.md) | Declares a method to create instances in place of the default constructor. |
| [UxmlDescriptionCache](UIElements.UxmlDescriptionCache.md) | Contains pre-processed information about UXML attribute descriptions to avoid relying on reflection. |
| [UxmlDoubleAttributeDescription](UIElements.UxmlDoubleAttributeDescription.md) | Describes a UXML double attribute. |
| [UxmlElementAttribute](UIElements.UxmlElementAttribute.md) | Declares a custom control. |
| [UxmlEnumAttributeDescription<T0>](UIElements.UxmlEnumAttributeDescription_1.md) | Describes a UXML attribute representing an enum as a string. |
| [UxmlEnumeration](UIElements.UxmlEnumeration.md) | Restricts the value of an attribute to be taken from a list of values. |
| [UxmlFloatAttributeDescription](UIElements.UxmlFloatAttributeDescription.md) | Describes a UXML float attribute. |
| [UxmlHash128AttributeDescription](UIElements.UxmlHash128AttributeDescription.md) | Describes a UXML Hash128 attribute. |
| [UxmlIgnoreAttribute](UIElements.UxmlIgnoreAttribute.md) | Used for fields that are serialized but do not come from UXML data, such as UxmlSerializedData.uxmlAssetId. |
| [UxmlIntAttributeDescription](UIElements.UxmlIntAttributeDescription.md) | Describes a UXML int attribute. |
| [UxmlLongAttributeDescription](UIElements.UxmlLongAttributeDescription.md) | Describes a UXML long attribute. |
| [UxmlObjectAttribute](UIElements.UxmlObjectAttribute.md) | Declares that a class can be instantiated from UXML and contain UXML attributes. The UxmlSerializedData includes a generated UxmlSerializedData.CreateInstance method that uses the default constructor. You can use the UxmlCreateInstanceMethodAttribute to replace the default behaviour and provide your own creation method. |
| [UxmlObjectReferenceAttribute](UIElements.UxmlObjectReferenceAttribute.md) | Declares that a field or property is associated with nested UXML objects. |
| [UxmlSerializedData](UIElements.UxmlSerializedData.md) | Generates an instance of the declaring element when the UxmlElementAttribute is used in a custom control. |
| [UxmlSerializedDataUtility](UIElements.UxmlSerializedDataUtility.md) | This is used by the code generator when a custom control is using the UxmlElementAttribute. |
| [UxmlStringAttributeDescription](UIElements.UxmlStringAttributeDescription.md) | Describes a UXML string attribute. |
| [UxmlTypeAttributeDescription<T0>](UIElements.UxmlTypeAttributeDescription_1.md) | Describes an XML System.Type attribute. |
| [UxmlTypeReferenceAttribute](UIElements.UxmlTypeReferenceAttribute.md) | Provides information about the expected type when applied to a Type field or property that has the UxmlAttributeAttribute attribute. |
| [UxmlTypeRestriction](UIElements.UxmlTypeRestriction.md) | Base class to restricts the value of an attribute. |
| [UxmlUnsignedIntAttributeDescription](UIElements.UxmlUnsignedIntAttributeDescription.md) | Describes a UXML uint attribute. |
| [UxmlUnsignedLongAttributeDescription](UIElements.UxmlUnsignedLongAttributeDescription.md) | Describes a UXML ulong attribute. |
| [UxmlValueBounds](UIElements.UxmlValueBounds.md) | Restricts the value of an attribute to be within the specified bounds. |
| [UxmlValueMatches](UIElements.UxmlValueMatches.md) | Restricts the value of an attribute to match a regular expression. |
| [ValidateCommandEvent](UIElements.ValidateCommandEvent.md) | This event is sent by the Editor while it determines whether the command will be handled by an element in the panel. |
| [ValueAnimation<T0>](UIElements.Experimental.ValueAnimation_1.md) | Implementation object for transition animations. |
| [Vector2Field](UIElements.Vector2Field.md) | A Vector2 field. For more information, refer to UXML element Vector2Field. |
| [Vector2IntField](UIElements.Vector2IntField.md) | A Vector2Int field. For more information, refer to UXML element Vector2IntField. |
| [Vector3Field](UIElements.Vector3Field.md) | A Vector3 field. For more information, refer to UXML element Vector3Field. |
| [Vector3IntField](UIElements.Vector3IntField.md) | A Vector3Int field. For more information, refer to UXML element Vector3IntField. |
| [Vector4Field](UIElements.Vector4Field.md) | A Vector4 field. For more information, refer to UXML element Vector4Field. |
| [VectorImage](UIElements.VectorImage.md) | An asset that represents a vector image. |
| [VisualElement](UIElements.VisualElement.md) | Base class for objects that are part of the UIElements visual tree. |
| [VisualElementExtensions](UIElements.VisualElementExtensions.md) | VisualElementExtensions is a set of extension methods useful for VisualElement. |
| [VisualElementFocusChangeDirection](UIElements.VisualElementFocusChangeDirection.md) | Define focus change directions for the VisualElementFocusRing. |
| [VisualElementFocusRing](UIElements.VisualElementFocusRing.md) | Implementation of a linear focus ring. Elements are sorted according to their focusIndex. |
| [VisualTreeAsset](UIElements.VisualTreeAsset.md) | An instance of this class holds a tree of VisualElementAsset's, created from a UXML file. Each node in the file corresponds to a VisualElementAsset. You can clone a VisualTreeAsset to create a tree of VisualElement's. Note: You can't generate a VisualTreeAsset from raw UXML at runtime. |
| [WheelEvent](UIElements.WheelEvent.md) | This event is sent when the mouse wheel moves. |

### Structs

| Struct | Description |
| --- | --- |
| [Angle](UIElements.Angle.md) | Represents an angle value. |
| [Background](UIElements.Background.md) | Describes a VisualElement background. |
| [BackgroundPosition](UIElements.BackgroundPosition.md) | Script interface for VisualElement background-position style property IStyle.BackgroundPosition. |
| [BackgroundRepeat](UIElements.BackgroundRepeat.md) | Script interface for VisualElement background-repeat style property IStyle.backgroundRepeat. |
| [BackgroundSize](UIElements.BackgroundSize.md) | Script interface for VisualElement background-size style property IStyle.BackgroundSize. |
| [BindablePropertyChangedEventArgs](UIElements.BindablePropertyChangedEventArgs.md) | Provides information about the property that has changed. |
| [BindingActivationContext](UIElements.BindingActivationContext.md) | Contains information passed to binding instances during registration and deregistration. |
| [BindingContext](UIElements.BindingContext.md) | Context object containing the necessary information to resolve a binding. |
| [BindingId](UIElements.BindingId.md) | Defines a binding property that serves as an identifier for the binding system. |
| [BindingInfo](UIElements.BindingInfo.md) | Provides information about a binding. |
| [BindingResult](UIElements.BindingResult.md) | Provides information about the binding update. |
| [CanStartDragArgs](UIElements.CanStartDragArgs.md) | Information about a drag-and-drop operation that is about to start. See BaseVerticalCollectionView.canStartDrag. |
| [CreationContext](UIElements.CreationContext.md) | This structure holds information used during UXML template instantiation. |
| [Cursor](UIElements.Cursor.md) | Script interface for VisualElement cursor style property IStyle.cursor. |
| [CustomStyleProperty<T0>](UIElements.CustomStyleProperty_1.md) | Define a custom style property for an element to be retrieved with CustomStyleResolvedEvent. |
| [DataSourceContext](UIElements.DataSourceContext.md) | Contains information about the data source and data source path of a binding. |
| [DataSourceContextChanged](UIElements.DataSourceContextChanged.md) | Contains information passed to binding instances when the resolved data source context has changed. |
| [EasingFunction](UIElements.EasingFunction.md) | Determines how intermediate values are calculated for a transition. |
| [EventDispatcherGate](UIElements.EventDispatcherGate.md) | Gates control when the dispatcher processes events. |
| [FillGradient](UIElements.FillGradient.md) | Describes a fill gradient used for rendering filled shapes in Painter2D. The start, end , center, focus, and radius properties are pixel coordinate relative to the painter's coordinate system. |
| [FilterFunction](UIElements.FilterFunction.md) | Represents a filter function that holds the definition and parameters of a filter. |
| [FilterParameter](UIElements.FilterParameter.md) | Represents a filter parameter for a FilterFunctionDefinition. |
| [FilterParameterDeclaration](UIElements.FilterParameterDeclaration.md) | The filter parameter declaration for a FilterFunctionDefinition. |
| [FilterPassContext](UIElements.FilterPassContext.md) | The context of the filter. |
| [FontDefinition](UIElements.FontDefinition.md) | Describes a VisualElement font. |
| [HandleDragAndDropArgs](UIElements.HandleDragAndDropArgs.md) | Information about a drag-and-drop operation in progress. See BaseVerticalCollectionView.dragAndDropUpdate and BaseVerticalCollectionView.handleDrop. |
| [Length](UIElements.Length.md) | Represents a distance value. |
| [ManipulatorActivationFilter](UIElements.ManipulatorActivationFilter.md) | Defines conditions for manipulators to respond to specific events. |
| [MaterialDefinition](UIElements.MaterialDefinition.md) | Describes a VisualElement material. |
| [MeshGenerationNode](UIElements.MeshGenerationNode.md) | Contains a part of the draw sequence of a VisualElement. You can use it in a job to add nested draw calls. |
| [ParameterBinding](UIElements.ParameterBinding.md) | Represents a binding of a parameter index to a post-processing material property. |
| [PostProcessingMargins](UIElements.PostProcessingMargins.md) | The post-processing margins required by a FilterFunction. |
| [PostProcessingPass](UIElements.PostProcessingPass.md) | Represents a post-processing effect that can be applied to a visual element. This is used as part of a FilterFunctionDefinition. |
| [Ratio](UIElements.Ratio.md) | Represents a ratio, used for Aspect Ratio style property. |
| [Rotate](UIElements.Rotate.md) | Provides rotation information for visual elements that rotates around the TransformOrigin. Positive values represent clockwise rotation. |
| [Scale](UIElements.Scale.md) | Represents the scale applied as element transformations. The center point that doesn't move when the scaling is applied is the TransformOrigin. |
| [SetupDragAndDropArgs](UIElements.SetupDragAndDropArgs.md) | Information about a drag-and-drop operation that just started. You can use it to store generic data for the rest of the drag. See BaseVerticalCollectionView.setupDragAndDrop. |
| [StartDragArgs](UIElements.StartDragArgs.md) | Provides entry points to initialize the new drag-and-drop operation. |
| [StyleBackground](UIElements.StyleBackground.md) | Style value that can be either a Background or a StyleKeyword. |
| [StyleBackgroundPosition](UIElements.StyleBackgroundPosition.md) | Represents a style value that can be either a BackgroundPosition or a StyleKeyword. |
| [StyleBackgroundRepeat](UIElements.StyleBackgroundRepeat.md) | Represents a style value that can be either a BackgroundRepeat or a StyleKeyword. |
| [StyleBackgroundSize](UIElements.StyleBackgroundSize.md) | Represents a style value that can be either a BackgroundSize or a StyleKeyword. |
| [StyleColor](UIElements.StyleColor.md) | Style value that can be either a Color or a StyleKeyword. |
| [StyleCursor](UIElements.StyleCursor.md) | Style value that can be either a Cursor or a StyleKeyword. |
| [StyleEnum<T0>](UIElements.StyleEnum_1.md) | Style value that can be either an enum or a StyleKeyword. |
| [StyleFloat](UIElements.StyleFloat.md) | Style value that can be either a float or a StyleKeyword. |
| [StyleFont](UIElements.StyleFont.md) | Style value that can be either a Font or a StyleKeyword. |
| [StyleFontDefinition](UIElements.StyleFontDefinition.md) | Style value that can be either a FontDefinition or a StyleKeyword. |
| [StyleInt](UIElements.StyleInt.md) | Style value that can be either an integer or a StyleKeyword. |
| [StyleLength](UIElements.StyleLength.md) | Style value that can be either a Length or a StyleKeyword. |
| [StyleList<T0>](UIElements.StyleList_1.md) | Style value that can be either a list or a StyleKeyword. |
| [StyleMaterialDefinition](UIElements.StyleMaterialDefinition.md) | Style value that can be either a Material or a StyleKeyword. |
| [StylePropertyName](UIElements.StylePropertyName.md) | Defines the name of a style property. |
| [StylePropertyNameCollection](UIElements.StylePropertyNameCollection.md) | Collection of StylePropertyName. |
| [StyleRatio](UIElements.StyleRatio.md) | Represents a ratio value, denotes the proportion between two unitless values. |
| [StyleRotate](UIElements.StyleRotate.md) | Represents a style value that can be either a Rotate or a StyleKeyword. |
| [StyleScale](UIElements.StyleScale.md) | Style value that can be either a Scale or a StyleKeyword. |
| [StyleTextAutoSize](UIElements.StyleTextAutoSize.md) | Style value that can be either a TextAutoSize or a StyleKeyword. |
| [StyleTextShadow](UIElements.StyleTextShadow.md) | Style value that can be either a TextShadow or a StyleKeyword. |
| [StyleTransformOrigin](UIElements.StyleTransformOrigin.md) | Represents a style value that can be either a TransformOrigin or a StyleKeyword. |
| [StyleTranslate](UIElements.StyleTranslate.md) | Style value that can be either a Translate or a StyleKeyword. |
| [StyleValues](UIElements.Experimental.StyleValues.md) | Container object used to animate multiple style values at once. |
| [TempMeshAllocator](UIElements.TempMeshAllocator.md) | Used in jobs to allocate UI Toolkit temporary meshes. |
| [TextAutoSize](UIElements.TextAutoSize.md) | Setting controls automatic font‑size adjustment. |
| [TextShadow](UIElements.TextShadow.md) | Script interface for VisualElement text-shadow style property IStyle.textShadow. |
| [TimerState](UIElements.TimerState.md) | Contains timing information of IVisualElementScheduler events. |
| [TimeValue](UIElements.TimeValue.md) | Represents a time value. |
| [ToggleButtonGroupState](UIElements.ToggleButtonGroupState.md) | The structure that keeps track of the Button states inside a ToggleButtonGroup. |
| [TransformOrigin](UIElements.TransformOrigin.md) | Represents the point of origin where the transformations (Scale, Translate, and Rotate) are applied. |
| [Translate](UIElements.Translate.md) | Represents a translation of the object. Percentage values in X and Y are relative to the width and height of the visual element where the style value is applied. |
| [TreeViewItemData<T0>](UIElements.TreeViewItemData_1.md) | Item structure provided to a TreeView using the default implementation. For more information on usage, refer to TreeView and Create list and tree views. |
| [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md) | Utility Object that constructs a set of selection rules to be run on a root visual element. |
| [UQueryState<T0>](UIElements.UQueryState_1.md) | Query object containing all the selection rules. The object can be saved and rerun later without re-allocating memory. |
| [UxmlAttributeNames](UIElements.UxmlAttributeNames.md) | Holds the description data of a UXML attribute. |
| [Vertex](UIElements.Vertex.md) | Represents a vertex of geometry for drawing content of VisualElement. |
| [VisualElementStyleSheetSet](UIElements.VisualElementStyleSheetSet.md) | This structure manipulates the set of StyleSheet objects attached to the owner VisualElement. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AddressMode](UIElements.AddressMode.md) | Specifies how the gradient is sampled when UV coordinates are outside the [0, 1] range. |
| [Align](UIElements.Align.md) | Defines the alignment behavior along an axis. |
| [AlternatingRowBackground](UIElements.AlternatingRowBackground.md) | Options to display alternating background colors for collection view rows. |
| [AngleUnit](UIElements.AngleUnit.md) | Unit of measurement used to express the value of an Angle. |
| [ArcDirection](UIElements.ArcDirection.md) | Direction to use when defining an arc (see Painter2D.Arc). |
| [BackgroundPositionKeyword](UIElements.BackgroundPositionKeyword.md) | Defines the position of the background. |
| [BackgroundSizeType](UIElements.BackgroundSizeType.md) | Defines the size of the background. |
| [BindingLogLevel](UIElements.BindingLogLevel.md) | Options to change the log level for warnings that occur during the update of data bindings. |
| [BindingMode](UIElements.BindingMode.md) | Binding mode to control how a binding is updated. |
| [BindingSourceSelectionMode](UIElements.BindingSourceSelectionMode.md) | Option to change the data source assignation when using Data Binding in collection views. |
| [BindingStatus](UIElements.BindingStatus.md) | Status to report the result of a binding update. |
| [BindingUpdateTrigger](UIElements.BindingUpdateTrigger.md) | Option to tell a binding when to update. |
| [CallbackOptions](UIElements.CallbackOptions.md) | Extra properties that can be used in CallbackEventHandler.RegisterCallback\_1. |
| [CollectionVirtualizationMethod](UIElements.CollectionVirtualizationMethod.md) | Options to change the virtualization method used by the collection view to display its content. |
| [ColumnSortingMode](UIElements.ColumnSortingMode.md) | Defines the sorting mode of a MultiColumnListView or MultiColumnTreeView. |
| [ContextType](UIElements.ContextType.md) | Describes in which context a VisualElement hierarchy is being run. |
| [DeltaSpeed](UIElements.DeltaSpeed.md) | Speed at which the value changes for a given input device delta. |
| [DisplayStyle](UIElements.DisplayStyle.md) | Defines how an element is displayed in the layout. |
| [DragAndDropPosition](UIElements.DragAndDropPosition.md) | Position where the drop operation occurs. |
| [DragVisualMode](UIElements.DragVisualMode.md) | The status of a drag-and-drop operation. |
| [DropdownMenuSizeMode](UIElements.DropdownMenuSizeMode.md) | Mode used to calculate the width of a dropdown. |
| [DynamicAtlasFilters](UIElements.DynamicAtlasFilters.md) | Options to enable or disable filters for the dynamic atlas. |
| [EasingMode](UIElements.EasingMode.md) | Represents a mathematical function that describes the rate at which a numerical value changes. |
| [EditorTextRenderingMode](UIElements.EditorTextRenderingMode.md) | Defines how the editor rendering the text by default |
| [EventInterestOptions](UIElements.EventInterestOptions.md) | Options used as arguments for EventInterestAttribute when the affected method treats events in a general, non type-specific manner. |
| [FillRule](UIElements.FillRule.md) | The fill rule to use when filling shapes with Painter2D.Fill. |
| [FilterFunctionType](UIElements.FilterFunctionType.md) | The filter function type for a FilterFunction . |
| [FilterParameterType](UIElements.FilterParameterType.md) | The type of a filter parameter. |
| [FlexDirection](UIElements.FlexDirection.md) | Defines the main-axis of the flex layout. |
| [GradientType](UIElements.GradientType.md) | Specifies the type of gradient to use for color interpolation. |
| [HelpBoxMessageType](UIElements.HelpBoxMessageType.md) | User message types. |
| [Justify](UIElements.Justify.md) | Defines the alignment along the main axis, how is extra space distributed. |
| [KeyboardNavigationOperation](UIElements.KeyboardNavigationOperation.md) | Represents an operation that the user is trying to accomplish through a specific input mechanism. |
| [LanguageDirection](UIElements.LanguageDirection.md) | Indicates the directionality of the element's text. The value cascades to child elements. |
| [LengthUnit](UIElements.LengthUnit.md) | Describes how to interpret a Length value. |
| [LibraryVisibility](UIElements.LibraryVisibility.md) | Controls the visibility of the UxmlElement in the UI Builder Library projects tab. |
| [LineCap](UIElements.LineCap.md) | Cap types for the beginning and end of paths (see Painter2D.lineCap). |
| [LineJoin](UIElements.LineJoin.md) | Join types connecting two sub-paths (see Painter2D.lineJoin). |
| [ListViewReorderMode](UIElements.ListViewReorderMode.md) | Options to change the drag-and-drop mode for items in the ListView. |
| [MouseButton](UIElements.MouseButton.md) | Enumerates the mouse buttons to identify specific mouse button interactions. |
| [Overflow](UIElements.Overflow.md) | Defines what should happened if content overflows an element bounds. |
| [OverflowClipBox](UIElements.OverflowClipBox.md) | Boxes against which the VisualElement content is clipped. |
| [PanelRenderMode](UIElements.PanelRenderMode.md) | Determines how a panel is rendered. |
| [PanelScaleMode](UIElements.PanelScaleMode.md) | Options that specify how elements in the panel scale when the screen size changes. See PanelSettings.scaleMode. |
| [PanelScreenMatchMode](UIElements.PanelScreenMatchMode.md) | Options that specify how to scale the panel area when the aspect ratio of the current screen resolution does not match the reference resolution. See PanelSettings.screenMatchMode. |
| [PenButton](UIElements.PenButton.md) | Describes a PenButton. Based on W3 conventions: https://www.w3.org/TR/pointerevents2/#the-buttons-property. |
| [PickingMode](UIElements.PickingMode.md) | Describes the picking behavior. See VisualElement.pickingMode. |
| [Pivot](UIElements.Pivot.md) | Enum value used to specify the origin point of a UIDocument. |
| [PivotReferenceSize](UIElements.PivotReferenceSize.md) | Enum value used to specify the size used to compute the Pivot position. |
| [Position](UIElements.Position.md) | Defines how the position values are interpreted by the layout engine. |
| [PropagationPhase](UIElements.PropagationPhase.md) | The propagation phases of an event. |
| [Repeat](UIElements.Repeat.md) | Defines how the background is repeated. |
| [ScrollerVisibility](UIElements.ScrollerVisibility.md) | Options for controlling the visibility of scroll bars in the ScrollView. |
| [ScrollViewMode](UIElements.ScrollViewMode.md) | Configurations of the ScrollView to influence the layout of its contents and how scrollbars appear. ScrollView.mode |
| [SelectionType](UIElements.SelectionType.md) | Controls how many items can be selected at once. |
| [SliceType](UIElements.SliceType.md) | The slice type determines whether the center of the image is scaled or tiled. |
| [SliderDirection](UIElements.SliderDirection.md) | This is the direction of the Slider and SliderInt. |
| [SortDirection](UIElements.SortDirection.md) | The sort direction. |
| [StyleKeyword](UIElements.StyleKeyword.md) | Keyword that can be used on any style value types. |
| [TextAutoSizeMode](UIElements.TextAutoSizeMode.md) | Defines how a text element adapts its font-size. |
| [TextOverflow](UIElements.TextOverflow.md) | Specifies how the text Element treats hidden overflow content. |
| [TextOverflowPosition](UIElements.TextOverflowPosition.md) | Specifies which part of the text the Element replaces with an ellipsis when textOverflow is set to TextOverflow.Ellipsis. |
| [TextureOptions](UIElements.TextureOptions.md) | Flags describing how a texture must be used in the context of a draw command. |
| [TextureSlotCount](UIElements.TextureSlotCount.md) | The number of textures that UI Toolkit can bind simultaneously to the shader to reduce draw calls. |
| [TimeUnit](UIElements.TimeUnit.md) | Describes how to interpret a TimeValue. |
| [TransformOriginOffset](UIElements.TransformOriginOffset.md) | Specifies the alignment keywords for TransformOrigin. |
| [TrickleDown](UIElements.TrickleDown.md) | Use this enum to specify during which propagation phase the event handler is executed. |
| [TwoPaneSplitViewOrientation](UIElements.TwoPaneSplitViewOrientation.md) | Determines the orientation of the two resizable panes. |
| [UsageHints](UIElements.UsageHints.md) | Offers a set of options that describe the intended usage patterns of a VisualElement. These options serve as guidance for optimizations. You can set multiple usage hints on an element. For example, if both position and color change, you can set both DynamicTransform and DynamicColor. Note: Set the usage hints at edit time or before you add the VisualElement to a panel. In the case of transition, when it starts, the system might automatically add missing relevant usage hints to avoid regenerating geometry in every frame. However, this causes a one-frame performance penalty because the rendering data for the VisualElement and its descendants is regenerated. |
| [VersionChangeType](UIElements.VersionChangeType.md) | Value used to signify some changes in the VisualElement |
| [Visibility](UIElements.Visibility.md) | Style value that specifies whether or not a VisualElement is visible. |
| [WhiteSpace](UIElements.WhiteSpace.md) | Controls how whitespace and line breaks within an element's text are handled, similar to the CSS white-space property. Unlike the CSS property, only trailing whitespaces are collapsed, and whitespaces within the text are preserved. See white-space |
| [Wrap](UIElements.Wrap.md) | By default, items will all try to fit onto one line. You can change that and allow the items to wrap as needed with this property. |
