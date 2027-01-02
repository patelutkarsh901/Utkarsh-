from jnius import autoclass

PythonActivity = autoclass('org.kivy.android.PythonActivity')
WindowManager = autoclass('android.view.WindowManager')
LayoutParams = autoclass('android.view.WindowManager$LayoutParams')
Context = autoclass('android.content.Context')
Gravity = autoclass('android.view.Gravity')

def show_floating(view):
    activity = PythonActivity.mActivity
    wm = activity.getSystemService(Context.WINDOW_SERVICE)
    
    params = LayoutParams(
        LayoutParams.WRAP_CONTENT,
        LayoutParams.WRAP_CONTENT,
        LayoutParams.TYPE_APPLICATION_OVERLAY,
        LayoutParams.FLAG_NOT_FOCUSABLE,
        -3
    )
    params.gravity = Gravity.TOP | Gravity.CENTER_HORIZONTAL
    wm.addView(view, params)
