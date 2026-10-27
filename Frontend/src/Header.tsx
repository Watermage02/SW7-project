import "./App.css"

function Header(){

    return( //In returns you can write html code
        <header className='header'>
            <h1>P7 Air quality measurements</h1>
            <nav>
                <ul>
                    <li><a href="#">Dashboard</a></li>
                    <li><a href="#">Settings</a></li>
                </ul>
            </nav>
        </header>
        
    )
}

export default Header