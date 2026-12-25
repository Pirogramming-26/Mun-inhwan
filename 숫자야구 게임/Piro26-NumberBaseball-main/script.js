
// 게임에 필요한 변수
let answer = [];
let attempts = 9;
let game_over = false;

// HTML 요소 가져오기
let number1 = document.getElementById('number1');
let number2 = document.getElementById('number2');
let number3 = document.getElementById('number3');

let attempts_display = document.getElementById('attempts');
let results = document.getElementById('results');
let result_img = document.getElementById('game-result-img');
let submit_button = document.querySelector('.submit-button');

// 게임 초기화 함수
function initialize_game() {
    answer = [];
    attempts = 9;
    game_over = false;

    // 중복되지 않는 랜덤 숫자 3개 생성
    while (answer.length < 3) {
        let num = Math.floor(Math.random() * 10);

        if (!answer.includes(num)) {
            answer.push(num);
        }
    }

    // 화면 초기화
    number1.value = '';
    number2.value = '';
    number3.value = '';

    attempts_display.textContent = attempts;
    results.innerHTML = '';
    result_img.src = '';

    submit_button.disabled = false;

    console.log('정답:', answer);
}

// 숫자 확인 함수
function check_numbers() {

    // 게임 종료 확인
    if (game_over) {
        return;
    }

    // 입력한 숫자 가져오기
    let user = [
        number1.value,
        number2.value,
        number3.value
    ];

    // 빈 입력창 확인
    if (user[0] === '' || user[1] === '' || user[2] === '') {
        number1.value = '';
        number2.value = '';
        number3.value = '';

        number1.focus();
        return;
    }

    // 문자열을 숫자로 변환
    user[0] = Number(user[0]);
    user[1] = Number(user[1]);
    user[2] = Number(user[2]);

    // 스트라이크와 볼 초기화
    let strike = 0;
    let ball = 0;

    // 정답과 입력 숫자 비교
    for (let i = 0; i < 3; i++) {

        for (let j = 0; j < 3; j++) {

            if (user[i] === answer[j]) {

                if (i === j) {
                    strike++;
                }
                else {
                    ball++;
                }
            }
        }
    }

    // 시도 횟수 감소
    attempts--;
    attempts_display.textContent = attempts;

    // 결과 출력
    let result_text = '';

    if (strike === 0 && ball === 0) {
        result_text = '<span class="num-result out">O</span>';
    }
    else {
        result_text =
            strike + ' <span class="num-result strike">S</span> ' +
            ball + ' <span class="num-result ball">B</span>';
    }

    // 입력한 숫자와 결과를 한 줄에 출력
    results.innerHTML +=
        '<div class="result-row">' +
            '<div class="left">' +
                user[0] + ' ' + user[1] + ' ' + user[2] +
            '</div>' +
            '<div class="middle">:</div>' +
            '<div class="right">' +
                result_text +
            '</div>' +
        '</div>';

    // 입력창 초기화
    number1.value = '';
    number2.value = '';
    number3.value = '';

    number1.focus();

    // 승리 조건
    if (strike === 3) {
        game_over = true;
        result_img.src = './success.png';
        submit_button.disabled = true;
        return;
    }

    // 패배 조건
    if (attempts === 0) {
        game_over = true;
        result_img.src = './fail.png';
        submit_button.disabled = true;
        return;
    }
}

// 게임 시작
initialize_game();
