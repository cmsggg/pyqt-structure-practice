

# NOTE
# signal, view, controller, service, state, worker 까지 사용한 프로젝트 예시
# 계층구조 : view
#            ㄴ signal
#            ㄴ controller
#               ㄴ service
#               ㄴ state
#               ㄴ worker

import sys













if __name__ == "__main__":
    app = QApplication(sys.argv)

    view = CameraView()
    view.resize(420, 420)
    view.show()

    sys.exit(app.exec_())