import wx

class CalculatorFrame(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title='wxPython Calculator', size=(300, 400))
        self.panel = wx.Panel(self)
        self.last_button_pressed = None
        
        # Sizer for the entire layout
        self.main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Display area
        self.display = wx.TextCtrl(self.panel, style=wx.TE_RIGHT | wx.TE_READONLY)
        self.main_sizer.Add(self.display, 0, wx.EXPAND | wx.ALL, 5)
        
        # Button labels
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', 'C', '+',
            '='
        ]
        
        # Grid sizer for buttons
        grid_sizer = wx.GridSizer(rows=5, cols=4, hgap=5, vgap=5)
        
        for label in buttons:
            button = wx.Button(self.panel, label=label)
            button.Bind(wx.EVT_BUTTON, self.on_button_press)
            if label == '=':
                grid_sizer.Add(button, 0, wx.EXPAND)
            else:
                grid_sizer.Add(button, 0, wx.EXPAND)
                
        self.main_sizer.Add(grid_sizer, 1, wx.EXPAND | wx.ALL, 5)
        self.panel.SetSizer(self.main_sizer)
        self.Show()

    def on_button_press(self, event):
        label = event.GetEventObject().GetLabel()
        current_value = self.display.GetValue()
        
        if label == 'C':
            self.display.Clear()
        elif label == '=':
            if not current_value:
                return
            try:
                # Use eval carefully - for a simple calculator it's usually acceptable 
                # but in production you'd use a math expression parser.
                result = str(eval(current_value))
                self.display.SetValue(result)
            except Exception:
                self.display.SetValue("Error")
        else:
            self.display.SetValue(current_value + label)

if __name__ == '__main__':
    app = wx.App()
    frame = CalculatorFrame()
    app.MainLoop()
