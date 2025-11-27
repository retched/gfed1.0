#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;

 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq ''){
  error("No user was specified");
  exit;
}

if(exists($roster{$login}) == 0){
  error("<b>$login</b> is not a valid login");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  $opplogin = $cgi->param('opplogin');
  $gimmick = $cgi->param('gimmick');
  $title = $cgi->param('title');

  if($roster{$login}[$c_points] < 2*$gimmick){
    printpage($login,"You do not have enough points to make this challenge");
    exit;
  }
  if(exists($roster{$opplogin}) == 0){
    error("$opplogin no longer exists in this league");
    exit;
  }
  if($roster{$opplogin}[$c_hasopp] == 1){
    printpage($login,"$roster{$opplogin}[$c_name] has an opponent");
    exit;
  }
  @challenges = split(/\|/,$roster{$opplogin}[$c_challenges]);
  foreach $chall (@challenges){
    ($tlogin,$tgimmick,$ttitle) = split(/\+/,$chall);
    if($tlogin eq $login){
      printpage($login,"You've already challenged $roster{$opplogin}[$c_name]");
      exit;
    }
  }

  $roster{$opplogin}[$c_challenges] .= "$login+$gimmick+$title|";
  $roster{$login}[$c_points] -= 2*$gimmick;
  saveleague($leagueid);
  printpage($login,"Your challenge has been made to $roster{$opplogin}[$c_name]");  
  exit;
}else{
  error("Invalid Login and/or Password");
  exit;
}
