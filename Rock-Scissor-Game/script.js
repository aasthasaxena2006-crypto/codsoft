let playerScore = 0;
let computerScore = 0;
let roundNumber = 0;

const choices = ['rock', 'paper', 'scissors'];
const emojis = {
    rock: '✊',
    paper: '✋',
    scissors: '✌️'
};

const playerScoreEl = document.getElementById('player-score');
const computerScoreEl = document.getElementById('computer-score');
const roundNumberEl = document.getElementById('round-number');
const resultEl = document.getElementById('result');
const choiceBtns = document.querySelectorAll('.choice-btn');
const resetBtn = document.getElementById('reset-btn');

function getComputerChoice() {
    const randomIndex = Math.floor(Math.random() * choices.length);
    return choices[randomIndex];
}

function determineWinner(playerChoice, computerChoice) {
    if (playerChoice === computerChoice) {
        return 'draw';
    }
    
    if (
        (playerChoice === 'rock' && computerChoice === 'scissors') ||
        (playerChoice === 'paper' && computerChoice === 'rock') ||
        (playerChoice === 'scissors' && computerChoice === 'paper')
    ) {
        return 'win';
    }
    
    return 'lose';
}

function updateResult(result, playerChoice, computerChoice) {
    resultEl.classList.remove('win', 'lose', 'draw');
    
    const playerEmoji = emojis[playerChoice];
    const computerEmoji = emojis[computerChoice];
    
    if (result === 'win') {
        resultEl.innerHTML = `<p>You win! ${playerEmoji} beats ${computerEmoji}</p>`;
        resultEl.classList.add('win');
        playerScore++;
    } else if (result === 'lose') {
        resultEl.innerHTML = `<p>You lose! ${computerEmoji} beats ${playerEmoji}</p>`;
        resultEl.classList.add('lose');
        computerScore++;
    } else {
        resultEl.innerHTML = `<p>It's a draw! Both chose ${playerEmoji}</p>`;
        resultEl.classList.add('draw');
    }
    
    playerScoreEl.textContent = playerScore;
    computerScoreEl.textContent = computerScore;
    roundNumber++;
    roundNumberEl.textContent = roundNumber;
}

function playRound(playerChoice) {
    const computerChoice = getComputerChoice();
    const result = determineWinner(playerChoice, computerChoice);
    updateResult(result, playerChoice, computerChoice);
}

function resetGame() {
    playerScore = 0;
    computerScore = 0;
    roundNumber = 0;
    
    playerScoreEl.textContent = '0';
    computerScoreEl.textContent = '0';
    roundNumberEl.textContent = '0';
    
    resultEl.classList.remove('win', 'lose', 'draw');
    resultEl.innerHTML = '<p>Choose your weapon!</p>';
}

choiceBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const playerChoice = btn.getAttribute('data-choice');
        playRound(playerChoice);
    });
});

resetBtn.addEventListener('click', resetGame);
