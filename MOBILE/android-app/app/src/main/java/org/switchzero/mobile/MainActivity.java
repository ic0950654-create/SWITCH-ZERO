package org.switchzero.mobile;

import android.app.Activity;
import android.os.Bundle;
import android.view.InputDevice;
import android.view.KeyEvent;
import android.view.View;
import android.view.inputmethod.InputMethodManager;
import android.content.Context;
import android.hardware.input.InputManager;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import org.json.JSONObject;
import java.io.OutputStream;
import java.io.InputStream;
import java.io.ByteArrayOutputStream;
import java.net.HttpURLConnection;
import java.net.URL;

public class MainActivity extends Activity implements InputManager.InputDeviceListener {
    private TextView status;
    private TextView devices;
    private TextView lastInput;
    private EditText endpoint;
    private InputManager inputManager;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        inputManager = (InputManager) getSystemService(Context.INPUT_SERVICE);
        inputManager.registerInputDeviceListener(this, null);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(24, 24, 24, 24);

        TextView title = new TextView(this);
        title.setText("SWITCH-ZERO Mobile · Simulation only");
        title.setTextSize(20);
        root.addView(title);

        status = new TextView(this);
        status.setText("상태: SIMULATION_ONLY");
        root.addView(status);

        devices = new TextView(this);
        root.addView(devices);

        lastInput = new TextView(this);
        lastInput.setText("마지막 입력: 없음");
        root.addView(lastInput);

        endpoint = new EditText(this);
        endpoint.setSingleLine(true);
        endpoint.setHint("PC 수신 주소 (예: http://192.168.0.10:8765/status)");
        root.addView(endpoint);

        Button send = new Button(this);
        send.setText("상태 보내기");
        send.setOnClickListener(v -> sendStatus());
        root.addView(send);

        TextView note = new TextView(this);
        note.setText("이 앱은 조이콘/HID 입력과 가상 상태만 다룹니다. Switch 명령, 인증 우회, 펌웨어 쓰기 기능은 없습니다.");
        root.addView(note);

        ScrollView scroll = new ScrollView(this);
        scroll.addView(root);
        setContentView(scroll);
        refreshDevices();
    }

    private void refreshDevices() {
        StringBuilder b = new StringBuilder("인식된 입력 장치:\n");
        boolean found = false;
        for (int id : inputManager.getInputDeviceIds()) {
            InputDevice d = inputManager.getInputDevice(id);
            if (d != null) {
                found = true;
                b.append("• ").append(d.getName())
                 .append(" (gamepad=").append(d.supportsSource(InputDevice.SOURCE_GAMEPAD))
                 .append(", joystick=").append(d.supportsSource(InputDevice.SOURCE_JOYSTICK))
                 .append(")\n");
            }
        }
        if (!found) b.append("외부 입력 장치가 아직 없습니다.");
        devices.setText(b.toString());
    }

    @Override public boolean dispatchKeyEvent(KeyEvent event) {
        if (event.getAction() == KeyEvent.ACTION_DOWN) {
            InputDevice d = event.getDevice();
            String name = d == null ? "unknown" : d.getName();
            lastInput.setText("마지막 입력: " + KeyEvent.keyCodeToString(event.getKeyCode()) + " / " + name);
        }
        return super.dispatchKeyEvent(event);
    }

    private void sendStatus() {
        final String target = endpoint.getText().toString().trim();
        if (target.isEmpty()) {
            status.setText("PC 주소를 먼저 입력하세요.");
            return;
        }
        final String controller = devices.getText().toString();
        final String key = lastInput.getText().toString();
        status.setText("PC로 상태 전송 중...");
        new Thread(() -> {
            HttpURLConnection connection = null;
            try {
                JSONObject json = new JSONObject();
                json.put("app", "SWITCH-ZERO-Mobile");
                json.put("mode", "simulation_only");
                json.put("controller_connected", !controller.contains("아직 없습니다."));
                json.put("controller_name", controller);
                json.put("last_input", key);
                json.put("console_access", false);

                connection = (HttpURLConnection) new URL(target).openConnection();
                connection.setRequestMethod("POST");
                connection.setConnectTimeout(4000);
                connection.setReadTimeout(4000);
                connection.setDoOutput(true);
                connection.setRequestProperty("Content-Type", "application/json; charset=utf-8");
                byte[] body = json.toString().getBytes("UTF-8");
                connection.setFixedLengthStreamingMode(body.length);
                try (OutputStream out = connection.getOutputStream()) { out.write(body); }
                final int code = connection.getResponseCode();
                InputStream responseStream = (code >= 200 && code < 300)
                        ? connection.getInputStream() : connection.getErrorStream();
                ByteArrayOutputStream responseBytes = new ByteArrayOutputStream();
                if (responseStream != null) {
                    byte[] buffer = new byte[1024];
                    int count;
                    while ((count = responseStream.read(buffer)) != -1) responseBytes.write(buffer, 0, count);
                    responseStream.close();
                }
                final String responseText = responseBytes.toString("UTF-8");
                String routeSummary = "경로 비교 결과: PC에서 아직 제공하지 않음";
                try {
                    JSONObject reply = new JSONObject(responseText);
                    JSONObject comparison = reply.optJSONObject("alternate_route_comparison");
                    if (comparison != null) {
                        JSONObject routes = comparison.optJSONObject("routes");
                        if (routes != null) {
                            JSONObject direct = routes.optJSONObject("direct_file");
                            JSONObject managed = routes.optJSONObject("managed_installer");
                            routeSummary = "경로 비교: " + comparison.optString("status", "unknown")
                                    + " / 일반 파일: " + (direct == null ? "unknown" : direct.optString("status", "unknown"))
                                    + " / 설치 관리자: " + (managed == null ? "unknown" : managed.optString("status", "unknown"));
                        }
                    }
                } catch (Exception ignored) { }
                final String display = "전송 결과: HTTP " + code + " (가상 상태만 전송)\\n" + routeSummary;
                runOnUiThread(() -> status.setText(display));
            } catch (Exception e) {
                runOnUiThread(() -> status.setText("전송 실패: " + e.getClass().getSimpleName()));
            } finally {
                if (connection != null) connection.disconnect();
            }
        }).start();
    }

    @Override public void onInputDeviceAdded(int id) { refreshDevices(); }
    @Override public void onInputDeviceRemoved(int id) { refreshDevices(); }
    @Override public void onInputDeviceChanged(int id) { refreshDevices(); }

    @Override protected void onDestroy() {
        super.onDestroy();
        inputManager.unregisterInputDeviceListener(this);
    }
}
